
import argparse
import csv
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

from resume_parser import process_resumes


def save_results(results: list[dict], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    # JSON report
    json_path = output_dir / "ranked_candidates.json"
    with json_path.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    # CSV report
    csv_path = output_dir / "ranked_candidates.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["rank", "name", "file", "score", "details"],
        )
        writer.writeheader()

        for rank, candidate in enumerate(results, start=1):
            writer.writerow({
                "rank": rank,
                "name": candidate["name"],
                "file": candidate["file"],
                "score": candidate["score"],
                "details": json.dumps(candidate["details"]),
            })

    # Markdown report
    md_path = output_dir / "report.md"
    with md_path.open("w", encoding="utf-8") as file:
        file.write("# Candidate Ranking Report\n\n")
        file.write("| Rank | Candidate | Resume | Match Score |\n")
        file.write("|---:|---|---|---:|\n")

        for rank, candidate in enumerate(results, start=1):
            name = candidate["name"] or "Unknown"
            file.write(
                f"| {rank} | {name} | {candidate['file']} "
                f"| {candidate['score']}% |\n"
            )

        file.write(
            "\n> AI-generated evaluations are decision-support "
            "information and require human review.\n"
        )

        for rank, candidate in enumerate(results, start=1):
            file.write(f"\n## {rank}. {candidate['name'] or 'Unknown'}\n\n")
            file.write(f"**Score:** {candidate['score']}%\n\n")
            file.write("```json\n")
            file.write(json.dumps(candidate["details"], indent=2))
            file.write("\n```\n")

    print("\nReports saved:")
    print(f"- {json_path}")
    print(f"- {csv_path}")
    print(f"- {md_path}")


def main():
    parser = argparse.ArgumentParser(
        description="AI-powered resume parsing and candidate ranking."
    )

    parser.add_argument(
        "--jd",
        required=True,
        help="Path to the job description text file.",
    )

    parser.add_argument(
        "--resumes",
        required=True,
        help="Path to the folder containing PDF/DOCX resumes.",
    )

    parser.add_argument(
        "--output",
        default="output",
        help="Directory for generated reports (default: output).",
    )

    args = parser.parse_args()

    project_root = Path(__file__).resolve().parent.parent
    load_dotenv(project_root / ".env")

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        parser.error(
            "GROQ_API_KEY is missing. Set it as an environment variable "
            "or in the project's .env file."
        )

    jd_path = Path(args.jd).expanduser().resolve()
    resume_folder = Path(args.resumes).expanduser().resolve()
    output_dir = Path(args.output).expanduser().resolve()

    if not jd_path.is_file():
        parser.error(f"Job description file not found: {jd_path}")

    job_description = jd_path.read_text(encoding="utf-8")

    client = Groq(api_key=api_key)

    try:
        results = process_resumes(
            client=client,
            job_description=job_description,
            resume_folder=resume_folder,
        )

        if not results:
            print("No resumes could be processed successfully.")
            return

        save_results(results, output_dir)

        print("\nCANDIDATE RANKING")
        for rank, candidate in enumerate(results, start=1):
            print(
                f"{rank}. {candidate['name'] or 'Unknown'} "
                f"- {candidate['score']}%"
            )

        print("\nAI-generated scores should be reviewed by a human.")

    except Exception as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

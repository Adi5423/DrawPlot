from pathlib import Path

from .groq_client import generate_table_spec_from_prompt
from .table_renderer import TableRenderer


def main():
    prompt = "Generate a table for all the formulas of Circle and curved surface area, 10 formulas, instead of symbols use /root format, no symbols, all the formulas with specific table and coloumn like in detail. horizontal format table."
    spec = generate_table_spec_from_prompt(prompt)

    output_file = (
        Path(__file__).resolve().parents[1] / "output" / "trig_table.png"
    )

    renderer = TableRenderer(spec)
    renderer.render(str(output_file))


if __name__ == "__main__":
    main()

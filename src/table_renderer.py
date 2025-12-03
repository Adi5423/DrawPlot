from typing import Dict, Any
from PIL import Image, ImageDraw, ImageFont

from .config import (
    IMAGE_WIDTH,
    IMAGE_HEIGHT,
    MARGIN,
    HEADER_HEIGHT,
    ROW_HEIGHT,
    COLUMN_WIDTH,
    FONT_PATH,
    FONT_BOLD_PATH,
    FONT_SIZE_HEADER,
    FONT_SIZE_CELL,
)


class TableRenderer:
    def __init__(self, spec: Dict[str, Any]):
        self.spec = spec

        # Base canvas size
        self.width = IMAGE_WIDTH
        self.height = IMAGE_HEIGHT

        # Create blank white image + drawing context
        self.image = Image.new("RGB", (self.width, self.height), "white")
        self.draw = ImageDraw.Draw(self.image)

        # Load fonts (bold for headers, regular for normal cells)
        try:
            self.font_header = ImageFont.truetype(FONT_BOLD_PATH, FONT_SIZE_HEADER)
            self.font_cell = ImageFont.truetype(FONT_PATH, FONT_SIZE_CELL)
        except Exception:
            # Fallback to default if fonts not available
            self.font_header = ImageFont.load_default()
            self.font_cell = ImageFont.load_default()

        # Extract spec
        self.columns = self.spec["columns"]  # list of {id, label}
        self.rows = self.spec["rows"]        # list of dicts per row
        self.style = self.spec.get("style", {})
        self.header_rows = self.style.get("header_rows", 1)

        # Will be filled in by compute_geometry()
        self.col_widths = []
        self.num_columns = 0
        self.num_rows = 0
        self.table_left = 0
        self.table_top = 0
        self.table_right = 0
        self.table_bottom = 0

    # -----------------------------------------------------------
    # GEOMETRY
    # -----------------------------------------------------------
    def compute_geometry(self):
        self.num_columns = len(self.columns)
        self.num_rows = len(self.rows)

        # Fixed width per column for now (we can later auto-size)
        self.col_widths = [COLUMN_WIDTH] * self.num_columns

        total_table_width = sum(self.col_widths)
        total_table_height = (
            HEADER_HEIGHT * self.header_rows + ROW_HEIGHT * self.num_rows
        )

        # Place table with margins from top-left
        self.table_left = MARGIN
        self.table_top = MARGIN
        self.table_right = self.table_left + total_table_width
        self.table_bottom = self.table_top + total_table_height

    # -----------------------------------------------------------
    # GRID LINES
    # -----------------------------------------------------------
    def draw_grid(self):
        # Outer border
        if self.style.get("show_outer_border", True):
            self.draw.rectangle(
                [self.table_left, self.table_top, self.table_right, self.table_bottom],
                outline="black",
                width=4,
            )

        # Vertical column lines
        x = self.table_left
        for w in self.col_widths:
            self.draw.line(
                [(x, self.table_top), (x, self.table_bottom)],
                fill="black",
                width=4,
            )
            x += w
        # Rightmost line
        self.draw.line(
            [(x, self.table_top), (x, self.table_bottom)],
            fill="black",
            width=4,
        )

        # Horizontal header lines
        y = self.table_top
        for _ in range(self.header_rows):
            self.draw.line(
                [(self.table_left, y), (self.table_right, y)],
                fill="black",
                width=4,
            )
            y += HEADER_HEIGHT

        # Data row lines
        for _ in self.rows:
            self.draw.line(
                [(self.table_left, y), (self.table_right, y)],
                fill="black",
                width=4,
            )
            y += ROW_HEIGHT

        # Bottom-most line
        self.draw.line(
            [(self.table_left, self.table_bottom), (self.table_right, self.table_bottom)],
            fill="black",
            width=4,
        )

    # -----------------------------------------------------------
    # TEXT HELPERS
    # -----------------------------------------------------------
    def draw_centered_text(self, text: str, x1: int, y1: int, x2: int, y2: int, font):
        """
        Draw text centered inside the rectangle [x1, y1, x2, y2].
        Uses textbbox (new API in Pillow).
        """
        bbox = self.draw.textbbox((0, 0), text, font=font)
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]

        cx = x1 + (x2 - x1 - w) / 2
        cy = y1 + (y2 - y1 - h) / 2

        self.draw.text((cx, cy), text, font=font, fill="black")

    def normalize_text(self, text: str) -> str:
        """
        Convert math symbols into plain-text friendly versions.

        - √x   ->  '/root x'
        - ∞    ->  'inf'
        """
        if not isinstance(text, str):
            text = str(text)

        # Infinity symbol to text
        text = text.replace("∞", "inf")

        # Square root symbol to '/root '
        text = text.replace("√", "/root ")

        return text

    # -----------------------------------------------------------
    # CONTENTS
    # -----------------------------------------------------------
    def draw_contents(self):
        # Header row(s)
        x = self.table_left
        y = self.table_top

        for col in self.columns:
            col_x1 = x
            col_x2 = x + COLUMN_WIDTH
            col_y1 = y
            col_y2 = y + HEADER_HEIGHT

            header_text = self.normalize_text(col["label"])
            self.draw_centered_text(
                header_text, col_x1, col_y1, col_x2, col_y2, self.font_header
            )

            x += COLUMN_WIDTH

        # Data rows
        y = self.table_top + HEADER_HEIGHT * self.header_rows

        for row in self.rows:
            x = self.table_left
            for col in self.columns:
                raw_value = row.get(col["id"], "")
                value = self.normalize_text(str(raw_value))

                col_x1 = x
                col_x2 = x + COLUMN_WIDTH
                col_y1 = y
                col_y2 = y + ROW_HEIGHT

                self.draw_centered_text(
                    value, col_x1, col_y1, col_x2, col_y2, self.font_cell
                )

                x += COLUMN_WIDTH

            y += ROW_HEIGHT

    # -----------------------------------------------------------
    # PUBLIC API
    # -----------------------------------------------------------
    def render(self, output_path: str):
        self.compute_geometry()
        self.draw_grid()
        self.draw_contents()
        self.image.save(output_path)
        print(f"[OK] Table saved → {output_path}")

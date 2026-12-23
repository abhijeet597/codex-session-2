import sqlite3
from pathlib import Path
  
DB = Path(__file__).parent / "support.db"
  
  
def find_order(order_id: str) -> dict | None:
      """Return the order as a dict, or None if there is no such order."""
      con = sqlite3.connect(DB)
      con.row_factory = sqlite3.Row
      row = con.execute(
          "SELECT * FROM orders WHERE order_id = ?", (order_id.strip(),)
      ).fetchone()
      con.close()
      return dict(row) if row else None

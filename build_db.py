
  
import sqlite3
from pathlib import Path
  
DB = Path(__file__).parent / "support.db"
  
ORDERS = [
      ("ORD-1001", "Acme Ltd", "shipped", "2026-06-14", 4210.00),
      ("ORD-1002", "Beacon Co", "processing", "2026-06-18", 1180.50),
      ("ORD-1003", "Corva Inc", "delivered", "2026-06-09", 3090.00),
      ("ORD-1004", "Delmar LLC", "cancelled", "2026-06-21", 0.00),
      ("ORD-1005", "Ferro GmbH", "shipped", "2026-06-22", 2755.25),
  ]
  
  
def main():
      if DB.exists():
          DB.unlink()
      con = sqlite3.connect(DB)
      con.execute(
          "CREATE TABLE orders ("
          "  order_id TEXT PRIMARY KEY,"
          "  customer TEXT NOT NULL,"
          "  status   TEXT NOT NULL,"
          "  placed   TEXT NOT NULL,"
          "  total    REAL NOT NULL)"
      )
      con.executemany(
          "INSERT INTO orders VALUES (?, ?, ?, ?, ?)", ORDERS)
      con.commit()
      con.close()
      print(f"wrote {DB.name} with {len(ORDERS)} orders")
  
  
if __name__ == "__main__":
      main()

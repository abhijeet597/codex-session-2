import sys
from pathlib import Path
  
sys.path.insert(0, str(Path(__file__).parent.parent))
  
import orders
  
  
def test_finds_an_existing_order():
      assert orders.find_order("ORD-1002")["customer"] == "Beacon Co"
  
  
def test_returns_none_for_an_unknown_order():
      assert orders.find_order("ORD-9999") is None
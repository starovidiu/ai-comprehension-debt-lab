"""Lab 03: shared writes bypass a business state transition."""
import sqlite3
from contextlib import closing

def database():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, state TEXT NOT NULL)")
    db.execute("INSERT INTO orders VALUES (1, 'paid')")
    db.commit()
    return db

def unsafe_shipping(db, order_id):
    with db:
        db.execute("UPDATE orders SET state='shipped' WHERE id=?", (order_id,))

def refund(db, order_id):
    transition(db, order_id, "paid", "refunded")

def transition(db, order_id, expected, target):
    if (expected, target) not in {("paid", "refunded"), ("paid", "shipped")}:
        raise ValueError("unsupported transition")
    with db:
        result = db.execute("UPDATE orders SET state=? WHERE id=? AND state=?",
                            (target, order_id, expected))
        if result.rowcount != 1:
            raise ValueError("order missing or invalid transition")

def guarded_shipping(db, order_id):
    transition(db, order_id, "paid", "shipped")

def state(db):
    return db.execute("SELECT state FROM orders WHERE id=1").fetchone()[0]

def demo():
    with closing(database()) as a, closing(database()) as b:
        refund(a, 1)
        refund(b, 1)
        unsafe_shipping(a, 1)
        try:
            guarded_shipping(b, 1)
        except ValueError:
            pass
        return {"unsafe_state_after_refund": state(a), "guarded_state_after_refund": state(b)}

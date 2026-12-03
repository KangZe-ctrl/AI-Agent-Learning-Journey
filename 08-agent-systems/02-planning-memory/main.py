import sqlite3
db=sqlite3.connect(":memory:")
db.execute("create table state(task text primary key,result text not null)")
deps={"search":[],"read":["search"],"write":["read"],"verify":["write"]}
def execute(task,active=None):
    active=set() if active is None else active
    if task in active: raise ValueError("cyclic plan")
    old=db.execute("select result from state where task=?",(task,)).fetchone()
    if old: return old[0]
    active.add(task)
    results=[execute(d,active) for d in deps[task]]
    active.remove(task)
    result=task+"("+",".join(results)+")"
    db.execute("insert into state values (?,?)",(task,result)); db.commit()
    return result
assert execute("verify")==execute("verify")
assert db.execute("select count(*) from state").fetchone()[0]==4
print(execute("verify"))

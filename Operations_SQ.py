class DS:
    def __init__(s):
        s.st=[];s.q=[]
        s.c=s.sh=0

    def show(s):
        print("Stack:",s.st)
        print("Queue:",s.q)
        print("Comparisons:",s.c,"Shifts:",s.sh)

    # STACK
    def st_create(s): s.st=[]
    def st_insert(s,x): s.st.append(x)
    def st_search(s,x):
        for i,v in enumerate(s.st):
            s.c+=1
            if v==x:return i
        return -1
    def st_delete(s):
        if s.st:s.st.pop()
    def st_update(s,p,x):
        if p<len(s.st): s.st[p]=x

    # QUEUE
    def q_create(s): s.q=[]
    def q_insert(s,x): s.q.append(x)
    def q_search(s,x):
        for i,v in enumerate(s.q):
            s.c+=1
            if v==x:return i
        return -1
    def q_delete(s):
        if s.q:
            s.q.pop(0)
            s.sh+=len(s.q)
    def q_update(s,p,x):
        if p<len(s.q): s.q[p]=x


x=DS()

while 1:
    print("\n1.Stack 2.Queue 3.Show 4.Exit")
    ch=int(input("Choice: "))

    if ch==4: break
    if ch==3:
        x.show()
        continue

    print("1.Create 2.Insert 3.Search 4.Delete 5.Update")
    op=int(input("Op: "))

    if ch==1:
        if op==1:x.st_create()
        elif op==2:x.st_insert(int(input("Value: ")))
        elif op==3:print(x.st_search(int(input("Search: "))))
        elif op==4:x.st_delete()
        elif op==5:
            p=int(input("Pos: "))
            v=int(input("Value: "))
            x.st_update(p,v)

    elif ch==2:
        if op==1:x.q_create()
        elif op==2:x.q_insert(int(input("Value: ")))
        elif op==3:print(x.q_search(int(input("Search: "))))
        elif op==4:x.q_delete()
        elif op==5:
            p=int(input("Pos: "))
            v=int(input("Value: "))
            x.q_update(p,v)

"""
PSEUDOCODE - Stack and Queue Operations with Metrics:

CLASS DS:
    STACK OPERATIONS:
        st_create(): Initialize empty stack
        st_insert(value): Push element
        st_search(value): Find element (count comparisons)
        st_delete(): Pop element
        st_update(position, value): Modify element
    
    QUEUE OPERATIONS:
        q_create(): Initialize empty queue
        q_insert(value): Enqueue element
        q_search(value): Find element (count comparisons)
        q_delete(): Dequeue element (count shifts)
        q_update(position, value): Modify element
    
    MAIN LOOP:
        Menu-driven interface for stack/queue operations
"""
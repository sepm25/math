
class Node:
    def __init__(s,d):
        s.d=d;s.n=s.p=None

class DS:
    def __init__(s):
        s.a=[];s.c=s.sh=0
        s.s=None
        s.d=None

    def show(s):
        print("Array:",s.a)

        t=s.s;print("SLL:",end=" ")
        while t: print(t.d,end=" "); t=t.n
        print()

        t=s.d;print("DLL:",end=" ")
        while t: print(t.d,end=" "); t=t.n
        print("\nComparisons:",s.c,"Shifts:",s.sh)

    # ARRAY
    def arr_insert(s,p,x):
        s.a.insert(p,x); s.sh+=len(s.a)-p-1
    def arr_search(s,x):
        for i,v in enumerate(s.a):
            s.c+=1
            if v==x:return i
        return -1
    def arr_delete(s,p):
        if p<len(s.a):
            s.sh+=len(s.a)-p-1
            s.a.pop(p)
    def arr_update(s,p,x):
        if p<len(s.a): s.a[p]=x
    def arr_reverse(s):
        s.a=s.a[::-1]

    # SLL
    def s_insert(s,p,x):
        n=Node(x)
        if p==0:n.n=s.s;s.s=n;return
        t=s.s
        for _ in range(p-1):
            if not t:return
            t=t.n
        n.n=t.n;t.n=n

    def s_search(s,x):
        t=s.s;i=0
        while t:
            s.c+=1
            if t.d==x:return i
            t=t.n;i+=1
        return -1

    def s_delete(s,p):
        if p==0 and s.s:s.s=s.s.n;return
        t=s.s
        for _ in range(p-1):
            if not t:return
            t=t.n
        if t and t.n:t.n=t.n.n

    def s_update(s,p,x):
        t=s.s
        for _ in range(p):
            if not t:return
            t=t.n
        if t:t.d=x

    def s_reverse(s):
        p=None;c=s.s
        while c:c.n,p,c=p,c,c.n
        s.s=p

    # DLL
    def d_insert(s,p,x):
        n=Node(x)
        if p==0:
            n.n=s.d
            if s.d:s.d.p=n
            s.d=n;return
        t=s.d
        for _ in range(p-1):
            if not t:return
            t=t.n
        n.n=t.n;n.p=t
        if t.n:t.n.p=n
        t.n=n

    def d_search(s,x):
        t=s.d;i=0
        while t:
            s.c+=1
            if t.d==x:return i
            t=t.n;i+=1
        return -1

    def d_delete(s,p):
        if p==0 and s.d:
            s.d=s.d.n
            if s.d:s.d.p=None
            return
        t=s.d
        for _ in range(p):
            if not t:return
            t=t.n
        if t:
            if t.p:t.p.n=t.n
            if t.n:t.n.p=t.p

    def d_update(s,p,x):
        t=s.d
        for _ in range(p):
            if not t:return
            t=t.n
        if t:t.d=x

    def d_reverse(s):
        t=s.d;p=None
        while t:
            t.p,t.n=t.n,t.p
            p=t;t=t.p
        s.d=p

x=DS()

while 1:
    print("\n1.Array 2.SLL 3.DLL 4.Show 5.Exit")
    ch=int(input("Choice: "))

    if ch==5: break
    if ch==4: x.show(); continue

    print("1.Insert 2.Search 3.Delete 4.Update 5.Reverse")
    op=int(input("Op: "))

    if op==1:
        p=int(input("Pos: "));v=int(input("Val: "))
        if ch==1:x.arr_insert(p,v)
        elif ch==2:x.s_insert(p,v)
        else:x.d_insert(p,v)

    elif op==2:
        v=int(input("Search: "))
        if ch==1:print(x.arr_search(v))
        elif ch==2:print(x.s_search(v))
        else:print(x.d_search(v))

    elif op==3:
        p=int(input("Pos: "))
        if ch==1:x.arr_delete(p)
        elif ch==2:x.s_delete(p)
        else:x.d_delete(p)

    elif op==4:
        p=int(input("Pos: "));v=int(input("Val: "))
        if ch==1:x.arr_update(p,v)
        elif ch==2:x.s_update(p,v)
        else:x.d_update(p,v)

    elif op==5:
        if ch==1:x.arr_reverse()
        elif ch==2:x.s_reverse()
        else:x.d_reverse()

"""
PSEUDOCODE - Array, Singly Linked List, Doubly Linked List Operations with Metrics:

CLASS DS:
    Maintains: Array, Singly Linked List, Doubly Linked List
    Tracks: Comparisons, Shifts
    
    ARRAY OPERATIONS:
        Insert, Search (count comparisons), Delete (count shifts),
        Update, Reverse
    
    SINGLY LINKED LIST OPERATIONS:
        Insert, Search (count comparisons), Delete, Update, Reverse
    
    DOUBLY LINKED LIST OPERATIONS:
        Insert, Search (count comparisons), Delete, Update, Reverse
    
    MENU-DRIVEN INTERFACE:
        Choose data structure type
        Choose operation (Insert, Search, Delete, Update, Reverse)
        Display with metrics
"""
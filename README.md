# MLA01104-AIES-LAB-EXPERIMENTS
### Gokul Aakash Shanmugam — 192525444

---

## PYTHON PROGRAMS

---

### 1. Breadth First Search (BFS)

**File:** `bfs.py`

**Algorithm:**
```
Start
Create Queue
Mark start node as visited
Enqueue start node
While Queue is not empty
    Dequeue a node
    Display node
    For each adjacent node
        If not visited
            Mark visited
            Enqueue node
End While
Stop
```

---

### 2. Depth First Search (DFS)

**File:** `dfs.py`

**Algorithm:**
```
Start
Create Stack
Push start node
While Stack is not empty
    Pop node
    If node not visited
        Mark visited
        Display node
        Push all adjacent nodes
End While
Stop
```

---

### 3. Uniform Cost Search (UCS)

**File:** `ucs.py`

**Algorithm:**
```
Start
Create Priority Queue
Insert start node with cost 0
While Queue is not empty
    Remove node with minimum cost
    If goal reached
        Stop
    Expand neighbors
    Update cost
    Insert into Queue
End While
Stop
```

---

### 4. A* Search

**File:** `a_star.py`

**Algorithm:**
```
Start
Create Priority Queue
Insert start node
While Queue is not empty
    Remove node with lowest f(n)
    If goal reached
        Stop
    Expand neighbors
    Calculate f(n) = g(n) + h(n)
    Insert into Queue
End While
Stop
```

---

### 5. Greedy Best First Search (GBFS)

**File:** `gbfs.py`

**Algorithm:**
```
Start
Create Priority Queue
Insert start node
While Queue is not empty
    Remove node with smallest heuristic
    If goal reached
        Stop
    Expand neighbors
    Insert neighbors using heuristic value
End While
Stop
```

---

### 6. Mini Max

**File:** `minimax.py`

**Algorithm:**
```
MiniMax(node)
If node is leaf
    Return value
If Maximizer
    Return maximum of child values
Else
    Return minimum of child values
End
```

---

### 7. Alpha-Beta Pruning

**File:** `alpha_beta.py`

**Algorithm:**
```
AlphaBeta(node, alpha, beta)
If node is leaf
    Return value
If Maximizer
    Update alpha
Else
    Update beta
If alpha >= beta
    Prune remaining branches
Return best value
```

---

### 8. Water Jug Problem

**File:** `water_jug.py`

**Algorithm:**
```
Start
Fill jug
Empty jug
Pour water from one jug to another
Repeat until target quantity is obtained
Display solution
Stop
```

---

### 9. N-Queen Problem

**File:** `nqueens.py`

**Algorithm:**
```
Start
Place queen in first row
For each row
    Check safe position
    Place queen
    Move to next row
    If no position
        Backtrack
End
Display solution
Stop
```

---

### 10. Crypt Arithmetic

**File:** `crypt_arithmetic.py`

**Algorithm:**
```
Start
Assign digits to letters
Check leading digit is not zero
Verify arithmetic equation
If valid
    Display solution
Else
    Try another assignment
Stop
```

---

### 11. 8-Puzzle Problem

**File:** `eight_puzzle.py`

**Algorithm:**
```
Start
Place initial state in Queue
While goal not reached
    Remove current state
    Generate possible moves
    Add new states
End While
Display solution path
Stop
```

---

### 12. CMD (Monkey and Banana Problem)

**File:** `monkey_banana.py`

**Algorithm:**
```
Start
Monkey moves to box
Monkey pushes box under banana
Monkey climbs box
Monkey picks banana
Goal achieved
Stop
```

---
---

## PROLOG PROGRAMS

---

### 1. Family Relations

**File:** `family.pl`

**Description:**
Facts about parent-child relationships and gender. Queries can find father, mother, grandparent, etc.

---

### 2. Extended Family (famili.pl)

**File:** `famili.pl`

**Description:**
Defines parent, male, female facts with rules for father, mother, grandparent, brother, and sister relationships.

---

### 3. Forward Chaining

**File:** `forward.pl`

**Description:**
Demonstrates forward chaining by deriving new facts from existing ones step by step until the goal is reached.

---

### 4. Backward Chaining

**File:** `backward.pl`

**Description:**
Demonstrates backward chaining by working from the goal back to known facts to prove a query.

---

### 5. Bird (Can Fly)

**File:** `bird.pl`

**Description:**
Facts about birds with rules to determine which birds can fly using negation as failure.

---

### 6. Planets

**File:** `planets.pl`

**Description:**
Facts classifying planets as terrestrial or gas giants (jovian) using Prolog facts.

---

### 7. Best First Search

**File:** `bestfirst.pl`

**Description:**
Implements Best First Search traversal using Prolog rules to find a path from start to goal node.

---

### 8. Diet Recommendation

**File:** `diet.pl`

**Description:**
A simple expert system that maps diseases to their recommended dietary advice.

---

### 9. Fruit Color

**File:** `fruit.pl`

**Description:**
Facts associating fruits with their colors, demonstrating simple Prolog fact-based knowledge base.

---

### 10. Medical Diagnosis

**File:** `medical.pl`

**Description:**
Maps symptoms to diseases using Prolog facts and a diagnose rule.

---

### 11. Medical Expert System — Forward Chaining

**File:** `medical_forward.pl`

**Description:**
A medical expert system using forward chaining to diagnose illness from symptoms and suggest treatment.

---

### 12. Medical Expert System — Backward Chaining

**File:** `medical_backward.pl`

**Description:**
A medical expert system using backward chaining to verify a diagnosis from given symptoms and suggest treatment.

---

### 13. Caesar / Loyalty Problem

**File:** `caesar.pl`

**Description:**
Demonstrates propositional logic through loyalty and betrayal rules among citizens and emperors.

---

### 14. Propositional Logic

**File:** `propositional.pl`

**Description:**
Represents a propositional logic knowledge base with facts and rules about food, eating habits, and toxicity.

---

### 15. Tower of Hanoi

**File:** `hanoi.pl`

**Description:**
Recursive solution to the Tower of Hanoi problem, printing disk movement instructions step by step.

---

### 16. Monkey and Banana Problem

**File:** `monkey.pl`

**Description:**
Models the classic AI planning problem where a monkey achieves a goal through a sequence of actions.

---

### 17. Student Database

**File:** `studentdb.pl`

**Description:**
A simple Prolog database storing student names and dates of birth as facts.

---

### 18. Teacher-Student Database

**File:** `teacher.pl`

**Description:**
Stores facts about students, instructors, courses, and enrollment to model a teaching knowledge base.

---

*End of Experiments*

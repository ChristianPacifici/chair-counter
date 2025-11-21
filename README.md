# Chair Counter - 2D ASCII Floor Plan Parser

The Chair Counter contains Python script that parse a 2D floor plan, 
and identifies walls and seed to define 'rooms', where room names are in parentheses `()`, 
and counts the instances of specific items ('W', 'P', 'S', 'C') within each room.
Each instance, is assigned to a specific chair type:
- W: wooden chair
- P: plastic chair
- S: sofa chair
- C: china chair

It utilizes **Flood Fill** algorithm, implemented using a **Breadth-First Search (BFS)**.

### How it actually works

1. Scan the whole grid looking for the room name like `(SomeRoomName)`. When it finds one, it picks a point roughly in the center of the text that's the starting seed.
2. Stat BFS from that seed and start scanning empty spaces in all four directions.
3. If the neighbor isn't a wall (`+`, `-`, `|`, `/`, `\`) and nobody's claimed it yet, mark it as visited, assign to the room, and put it on the queue.
4. Keep going until either hit walls/edge of the map, or there are no more empty spaces.
5. Do that for every room label.
6. After all the flooding is done, walk through the grid again and search for any `W`, `P`, `S`, or `C` you see in each room.

### Tests

Some tests can be found in the tests folder, including the one sent originally rooms.txt
The tests are parametrized using pytest
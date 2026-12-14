# Python Social Network & Recommendation Engine

A command-line professional social network simulator inspired by LinkedIn, built in Python as a team final project for a university **Data Structures** course. The application models users and their relationships using a custom **Graph** implementation, recommends new connections through **BFS** and customizable multi-factor scoring, and manages structured user records with custom **B-Tree** and **B+-Tree** indexing.

## Features

- **Custom Graph Modeling:** Implements `Vertex`, `Edge`, and undirected `Graph` structures from scratch (without external graph libraries), supporting vertex/edge CRUD operations, degree computation, and hub analytics.
- **Weighted Connection Recommendations:**
  - Runs **Breadth-First Search (BFS)** to compute shortest-path connection degrees across the social graph.
  - Ranks up to 20 suggested connections using user-customizable weights across five criteria:
    - Common specialties / skills
    - Workplace similarity
    - University match
    - Academic / professional field match
    - Inverse graph distance (`1 / distance`)
  - Includes an optional **score breakdown** detailing how each recommendation score was calculated.
- **Casual Recommendations:** Suggests 2nd-degree connections (friends of friends) and automatically fills remaining slots using similarity-based recommendations.
- **Key User Detection:** Identifies the top 10 most connected (hub) users in the network by vertex degree.
- **B-Tree Indexed Persistence:** Loads and synchronizes user records from JSON while maintaining a custom B-Tree index (`order = 4`) for structured key operations.
- **Full CLI Management & Reporting:**
  - Create, inspect, update, and delete user accounts (with cascading connection cleanup).
  - Add or remove connections between users with automatic JSON updates.
  - Display a formatted table of users sorted ascending or descending by **name**, **date of birth**, or **connection count**.
- **Complexity Analysis:** Includes a Big-O time complexity analysis for all menu operations in [`big-O.pdf`](./big-O.pdf).

## Project Structure

- `main.py` — Interactive 11-option command-line menu driving all network features.
- `network_manager.py` — Orchestration layer syncing the in-memory `SocialNetwork` graph with `DataManager` JSON persistence.
- `social_network.py` — Core domain logic for user/connection operations, friends-of-friends suggestions, and weighted BFS recommendations.
- `graph.py` — Custom undirected `Graph`, `Vertex`, and `Edge` implementation (adjacency list, vertex lookup map, and edge list) with `bfs`, `degree`, `top_vertices_by_degree`, and `bottom_vertices_by_degree`.
- `data_manager.py` — JSON storage layer supporting CRUD operations, multi-attribute sorting, tabular display, and B-Tree ID indexing.
- `btree.py` — Custom `BTree` and `BTreeNode` implementation (search, insertion with node splitting, and deletion with borrowing/merging).
- `b_plus_tree.py` — Custom B+-Tree implementation for indexed data storage.
- `user.py` — `User` data model (`id`, `name`, `dateOfBirth`, `specialties`, `universityLocation`, `workplace`, `field`, `connection_ids`).
- `input_handler.py` & `output_handler.py` — CLI input handling and formatted recommendation output.
- `big-O.pdf` — Big-O complexity analysis report for each menu operation.

## Team Project & Contributions

Developed collaboratively in a 2-person team. Key personal contributions included:
- Implementing the core `Graph` data structure and BFS shortest-path traversal (`graph.py`).
- Designing the `User` model and CLI input handling (`user.py`, `input_handler.py`).
- Performing and documenting the Big-O complexity analysis (`big-O.pdf`).

## Usage

Requires **Python 3** (uses only Python standard library modules: `json`, `collections`, `datetime`).

1. Place your user dataset file (`data.json`) in the project root directory.
2. Run the application:

```bash
python main.py
```

3. Select an option from the interactive terminal menu:

```text
1. Give suggestions (customizable weights + optional score breakdown)
2. Add a new user
3. Get information about a user
4. Update user information
5. Top 10 users with highest connections
6. Display users table (sorted by name, DOB, or connections)
7. Add a connection between two users
8. Delete a connection between two users
9. Delete a user account
10. Give casual suggestions
11. Exit
```

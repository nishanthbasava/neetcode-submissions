'''
Problem

Design a file system that lets you create paths and associate each one 
with a value.

A valid path is one or more segments of the form / followed by lowercase 
letters, e.g. /leetcode or /leetcode/problems. The empty string and / 
alone are not valid paths.

Implement the FileSystem class:

createPath(path, value) creates path with the given value and 
returns True. It returns False if the path already exists or 
if its parent path doesn't exist.
get(path) returns the value associated with path, or -1 if the 
path doesn't exist.

Example 1

fs = FileSystem()
fs.createPath("/a", 1)   # True
fs.get("/a")             # 1

Example 2

fs = FileSystem()
fs.createPath("/leet", 1)        # True
fs.createPath("/leet/code", 2)   # True
fs.get("/leet/code")             # 2
fs.createPath("/c/d", 1)         # False, parent "/c" doesn't exist
fs.get("/c")                     # -1

Constraints (from memory, so the exact numbers may be slightly off)

$2 \le$ path.length $\le 100$
$1 \le$ value $\le 10^9$
At most $10^4$ total calls to createPath and get
All paths passed in are valid
'''
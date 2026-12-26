# Computer Graphics Labs (CSE 342)

Organized lab task solutions for **CSE 342: Computer Graphics Lab** (Python / Matplotlib / NumPy + OpenGL/GLUT C++), plus original lab notebooks and notes.

## Lab Tasks

| Folder | Lab Topic | Language | Files |
|---|---|---|---:|
| [`lab_01_dda`](lab_01_dda/) | Lab 1 — DDA Line Drawing (3 lab tasks + 3 home tasks) | Python | 6 |
| [`lab_02_bresenham_line`](lab_02_bresenham_line/) | Lab 2 — Bresenham's Line Drawing (4 lab exercises + 4 home tasks) | Python | 8 |
| [`lab_03_midpoint_line`](lab_03_midpoint_line/) | Lab 3 — Mid-Point Line Generation (`(1, 1)` to `(5, 12)`) | Python | 1 |
| [`lab_06_3d_transformation`](lab_06_3d_transformation/) | Lab 6 — 3D Transformations (scaling, rotation, cube, reflection, 3D plot) | Python | 5 |
| [`lab_08_opengl_3d`](lab_08_opengl_3d/) | Lab 8 — OpenGL 3D Transformations (keyboard, mouse, arrows, idle, zoom) | C++ / OpenGL | 5 |

> **Notes:** Labs 4 (*Bresenham's Circle*) and 5 (*2D Transformation*) had no PDF sheets attached in Classroom/Drive, and Lab 7 was an OpenGL setup guide only. Original Jupyter notebooks covering those topics are preserved in the root folder below.

## Original Notebooks & Notes

- `2D trans.ipynb` — 2D geometric transformations
- `3D trans.ipynb` — 3D geometric transformations
- `Bresenham_Line.ipynb` — Bresenham's line drawing algorithm
- `Bresen Circle.ipynb` — Bresenham's circle drawing algorithm
- `Midpoint.ipynb` — Midpoint line/circle rasterization algorithm
- `Bresenham.docx` — Algorithm notes

## Running

**Python labs (Labs 1–6):**
```sh
pip install numpy matplotlib
python lab_01_dda/02_dda_line_types.py
```

**OpenGL labs (Lab 8 — Code::Blocks MinGW / FreeGLUT):**
```sh
g++ lab_08_opengl_3d/01_move_sphere.cpp -lopengl32 -lglu32 -lglut32 -o app
```

# Start a new project from this template

Delete this file in the new project once you have finished these steps.

1. On GitHub, open `project-template`, click **Use this template**, then **Create a new repository**.
2. Give it a short name with dashes instead of spaces, such as `airfoil-study`. Choose **Private** and create it.
3. In PowerShell, run these lines one at a time, with the new name in place of `NEW-NAME`:

   ```powershell
   cd ~\projects
   git clone https://github.com/massisi/NEW-NAME.git
   cd NEW-NAME
   uv sync
   uv run python code/example.py
   ```

   `git clone` downloads the project from GitHub. `uv sync` installs the Python packages. The last line should print a spring stiffness and `Saved results\example.png`.
4. Fill in the top of `README.md`: the goal, the headline result you are aiming for, and the plan.

When your own code works, delete `code/example.py`, `data/example.csv` and `results/example.png`, and point the picture links in `README.md` and `docs/report.md` to your own chart.

## Everyday commands

| To do this | Run this |
|---|---|
| Run a script | `uv run python code/example.py` |
| Open Jupyter | `uv run python -m jupyterlab` |
| Add a package | `uv add package-name` |
| Save and upload | `git add .` then `git commit -m "What changed"` then `git push` |

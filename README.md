Questions :

1.	Easiest vs Hardest Issues:
The easiest issues to fix were the formatting and syntax errors such as PEP8 spacing, removing the unused logging import, and eliminating the eval() statement. These required minimal code changes. The hardest issue was the misuse of global variables, as it required a structural redesign by converting the script into a class-based system. This change affected multiple functions and required careful handling to maintain functionality.
2.	False Positives:
Bandit reported the use of eval() as a medium-severity issue. While this was technically correct, in this context the eval("print('eval used')") line was harmless since it only executed a static string. Thus, it can be considered a mild false positive in this controlled environment.
3.	Integration into Workflow:
Static analysis tools should be integrated both locally and in continuous integration (CI). Developers can use pre-commit hooks to automatically run tools like Bandit, Flake8, and Pylint before committing code. In CI pipelines, these tools can run after each push to detect issues early, ensuring that no code with medium or high severity warnings enters production.
4.	Tangible Improvements:
After applying the fixes, the code became cleaner, safer, and more maintainable. It now handles invalid input gracefully, prevents crashes, follows consistent formatting, and avoids unsafe practices like using eval() or bare exceptions. Overall, the readability, robustness, and security of the code significantly improved, and the static analysis score increased from 4.8/10 to above 9/10.

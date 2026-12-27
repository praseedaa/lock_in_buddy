Git & GitHub Workflow Notes


1. Key Concepts

• Local Repository: The Git history saved on your computer.
• Remote Repository: The online backup of your project (e.g., on GitHub).
• origin: The default nickname (alias) for your remote repository URL so you don't have to type the full web link every time.

2. First-Time Setup (Connecting a Project to GitHub)

1. Link your online repository:bash
git remote add origin <repository-url>
Use code with caution.
2. Pull any existing remote files (like a README) and merge them:bash
git pull origin main --allow-unrelated-histories
Use code with caution.
3. Upload your code for the first time (links your local branch to origin):bash
git push -u origin main
Use code with caution.
(Note: Use master instead of main if your local branch is named master.)

3. Everyday Workflow (Saving & Uploading Updates)

1. Save the file in your code editor (Ctrl + S).
2. Stage the changes to prepare them for a snapshot:bash
git add .
Use code with caution.
3. Commit the snapshot to your local Git history with a message:bash
git commit -m "Describe your changes"
Use code with caution.
4. Push the committed changes to your online repository:bash
git push
Use code with caution.

4. Common Fixes

• Rejected push (fetch first / remote contains work you do not have): Run git pull to download and merge remote changes before running git push.
• Stuck in Vim editor (if you forget -m during commit): Type your message, press Esc, type :wq, and press Enter to save and exit.
Would you like me to format these notes as a Markdown (README.md) file to add directly to your project folder, or add a section on creating and switching branches?

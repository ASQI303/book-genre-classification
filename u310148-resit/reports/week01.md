# 📅 Week 1: Git & project scaffold

## 🛠️ 1. What I Built

- Summary: I tried to implement git workflow. I cloned remote repo on my local machine then I created three branches. After that I made some changes in each branch and finally merge all these changes together in the main branch.  
- Key tools used : I used Gitlab, VSCode and Terminal commands to implement these. 
- Artifact location : This link link to my Gitlab repo 
https://gitlab.uvt.nl/rmd/2026-fall/u310148.git

## How to run

In week 1 we did all these steps in Git Workflow using command lines and Web UI.
1. Create Remote Repository 
This was done by university.

2. Clone or Initialize locally
```console
git clone https://gitlab.uvt.nl/rmd/2026-fall/u310148.git
cd u310148
```

3. Create a branch(recommended)
For this I created three branches by VSCode, Gitlab and Terminal.
For terminal I used following command
```console
git branch Terminal-Branch
```

4. Switch and Make Changes 
Changes were made by editing Readme.md and week01.md
Switching was done using terminal:
git switch 'branch-name'

5. Stage Changes
Changes were stage by VSCode and by terminal using command:
```console
git add.
```

6. Commit Changes
Changes were committed using command:
```console
git commit -m "message"
```

7. Push to Remote
Changes were pushed using by VSCode or by command:
```console
git push origin 'branchname'
```

8. Open a pull request(if you want to review)
This was done to pull changes to remote by using Terminal:
```console
git pull origin main
```

9. Merge
Then I merged all the branches into main using Terminal:
```console
git merge Web-Interface-Branch
git merge VSCode-Branch
git merge Terminal-Branch
```
Then Push the main branch by:
```console
git push origin main
```
## 🔍 2. My Exploration

- What I investigated further : I investigated all the possible ways to implement these workflows. I created VSCode-Branch by using VSCode studio, Terminal-Branch by using terminal and Web-Interface-Branch using gitlab. I also learnt how to push and pull changes and how to merge all branches together.
- **What I tried and what I saw**: I made the same kind of change three different ways to compare them. In `VSCode-Branch` I edited `week01.md` in VS Code, in `Terminal-Branch` I used `git branch`, `git switch`, `git add` and `git commit` in the terminal, and in `Web-Interface-Branch` I edited the file on the GitLab web page. After that I merged the three branches into `main`, and the repository graph shows the three branches joining `main`. The merge was the hardest part, because GitLab said I had changes to commit while my local repository said everything was up to date.

## 🤖 3. Use of GenAI

- What I asked it to do: 
Git basics, 
WHat is staging area in github,
What is the difference between working directory and staging area?,
If we create branch from main in GitLab will it copy all content's of main branch, 
Why my Gitlab branches are different from my VSCode branches,
How do I write How to run in the command way
- What I got and did with it: All these prompts helped me to get the basic knowledge and understanding the workflow of git. It also helped me with understanding the concepts behind each workflow. 
- Risks or misuse noticed: So fars there were nothing out of ordinary, that I noticed. 

## 💬 4. Reflection

- How did this week's work support reproducibility or deployment?
In this week we learnt Gitlab. Gitlab supports reproducibilty and deployment through version control and collaboration. Using Gitlab you can post your code and your team can review or make changes before deployment.
- What was most confusing, or most interesting?
The communication and difference between remote repository and local repository was confusing. When I was trying to merge,  remote repository ask me to commit changes and local repository says everything is up to date.
- If someone else opened your repo today, what would help them use this part?
In my repository, someone can see my repository graph and check how I branched everything and merge them together. 
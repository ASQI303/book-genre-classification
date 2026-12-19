# 📅 Week 2: Bash, Make & Ruff

## 🛠️ 1. What I Built

- **Summary**: This week I have implelemented automated Git workflow of staging, commiting and pushing using Makefile.
- **Key Tools Used**: Git, Makefile
- **Artifact Location**: Makefile
 https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/main/Makefile?ref_type=heads
                        Automation.sh
 https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/main/scripts/automation.sh?ref_type=heads
- **How to Run**: 
## How to run

In week 2 we learnt about Makefile it is a plain text file that is used for autmating tasks using rules or target, dependencies and commands. So I will reproduce the Git Workflow using Makefile and automate it this Week. 

1. Create Remote Repository
This was done by university.

2. Clone or initialize locally
This is a one time taks so you don't need to automate it.

3. Create a branch (recommended)
I will create one branch this week insted of three.
make branch BRANCH=Make-Branch

4. Switch and Make Changes in the Branch
make switch Make-Branch

5. Stage Changes
make stage

6. Commit Changes 
make commit MESSAGE="Commit made by using Makefile"

7. Push to Remote 
make push BRANCH=Make-Branch

8. Open a pull request 
make pull BRANCH=main

9. Merge a branch into main
Should be done manually since it uses review
make merge BRANCH=Make-Branch

# How to automate whole Git Workflow using Makefile 

We can automate all the steps mentioned above by using automate.sh script. All we have to do is from the main directory. 

1. chmod +x scripts/automation.sh

2. scripts/automation.sh

3. press y

4. write message

5. scripts/automation.sh(This will automate steps 1 to 7)

6. make pull BRANCH=main

## 🔍 2. My Exploration

- **What I Investigated Further**: I investigated how to use Makefile and how to implement Git Workflow using MakeFile. How to automate Git Workflow using Makefile
- **What I tried and what I saw**: I wrote a Makefile where each step of my Git workflow is a target: `branch`, `switch`, `stage`, `commit`, `push`, `pull` and `merge`. For example, `make commit MESSAGE="..."` runs `git commit -m` for me. I started with only `branch`, `switch` and `stage` and added the other targets one by one. I used the Makefile for my own commits, so my history has several commits with the message "Commit made by using Makefile". I kept `merge` as a separate manual step because a merge should be reviewed. After that I wrote `scripts/automation.sh`, which shows the current branch and changes, asks me to confirm, asks for a commit message, and then runs `git add`, `git commit` and `git push` in one go.
- **What changed later**: These Makefile targets were replaced when the root `Makefile` became the pipeline Makefile in the resit (commit `e308db7`, 8 Nov 2026), so the current `Makefile` only has pipeline targets. The part of week 2 that is still in the repo is [scripts/automation.sh](../scripts/automation.sh). The old git-workflow Makefile is in the git history, for example at commit `9c6262b` (first version) and `0ceba19` (with all targets).

## 🤖 3. Use of GenAI


- **What I Asked It To Do**: How does can we use makefile to automate
Standard Git Workflow consists of following steps. 
1. Create Remote Repository 
2. Clone or Initialize Locally
3. Create a branch (recommended)
4. Make Changes
5. Stage Changes
6. Commit Chnages
7. Push to Remote
8. Open a pull request (if you want to review)
9. Merge after review

- **What I Got and Did With It**: 
# Variables
BRANCH ?= feature
MESSAGE ?= Update project

.PHONY: status branch add commit push workflow

status:
	git status

branch:
	git switch -c $(BRANCH)

add:
	git add .

commit:
	git commit -m "$(MESSAGE)"

push:
	git push -u origin $(BRANCH)

workflow:
	git add .
	git commit -m "$(MESSAGE)"
	git push -u origin $$(git branch --show-current)
- **Risks or Misuses You Noticed**: 

### AI–Reproducibility Connection

- How did your GenAI use (or non-use) affect the reproducibility of your work
  this week?
  It showed me how to use Makefile to automate Git workflow.
- Would the generated code need extra documentation or verification before
  someone else could rely on it? No

## 💬 4. Reflection

- How did this week's work support reproducibility or deployment?
WIth automatin.sh file you just have to make changes and write ./autmation.sh and it will stage, commit and push changes
- What was most confusing, or most interesting?
How to automate using .sh not using Makefile
- If someone else opened your repo today, what would help them use this part?
How to automate GitWorkflow.

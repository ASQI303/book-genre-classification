# 📅 Week 4: Environments & Docker

## 🛠️ 1. What I Built

- **Summary**: This week we learnt about virtual environementsand how to create containers.
- **Key Tools Used**: conda virtual environment (`envA`, Python 3.11, numpy 1.24.0), Dockerfile, Docker.
- **Artifact Location**: https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/tree/resit/exercises/week04-docker (moved from `Docker/` during the resit)
- **How to Run**:
    ## Virtual Enironment 
    # Create Environment envA 
    In the terminal 
    1. conda create -n envA python=3.11 -y
    2. conda activate envA
    3. python -m pip install numpy==1.24.0
    # Activating environment 
    1. conda activate envA 
    # Creating Dockerfile
    1. Create file name Dockerfile
    2. Fill the Dockerfile with Base system, Working directory, dependenct list, install dependency list and CMD command. 
    # Create imgage
    1. sudo docker build -t my_app:v1
    # Create container 
    1. sudo docker run --name my-running-container my_app:v1

## 🔍 2. My Exploration

- **What I Investigated Further**: I created virtual environment in GPU4EDU. There was descrepency between version sof tensorflow used in the project and the tensorflow installed in the GPU4EDU. 

## 🤖 3. Use of GenAI

- **What I Asked It To Do**:
1) What is difference between Dockerfile , image and container.
2) prompt: docker build -t my-app:v1 .
ERROR: permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
sudo docker build -t my_app:v1
3) prompt: docker run --name my-running-container my-app:v1
permission denied while trying to connect to the docker API at unix:///var/run/docker.sock
sudo docker run --name my-running-container my_app:v1
- **What I Got and Did With It**:
There issues while running commands in creating dockerimages and container. They were solved by adding sudo above them. 
- **Risks or Misuses You Noticed**: No I did not notice any risks or misuses. 

### AI–Reproducibility Connection

- How did your GenAI use (or non-use) affect the reproducibility of your work
  this week?
  I did not try to reproduce this weeks work. Looking back, the `sudo` fix only lives on my machine. Someone else on Linux would hit the same Docker permission error, so I now mention it in my README.
- Would the generated code need extra documentation or verification before
  someone else could rely on it?
  No

### This Week's Trade-off

- **Efficiency vs. learning**: Yes GenAI helped me
- **If you chose not to use GenAI for something**: I used edX and the lectures to create everything this week. I only used GenAI for the `sudo` permission errors.

### Responsible Use

- What did you do to make sure you *understood* the output rather than just
  used it?
  I tried to understand how the Dockerfile, images and Container works. I also tried too implement it into GPU4EDu but it did not work. 
- What principle were you following when you decided that was enough?
  I only keep a fix I can explain. With `sudo`, I understood that the error came from Docker's permissions (my user was not allowed to talk to the Docker daemon), not from my Dockerfile, so I accepted it.

## 💬 4. Reflection
- How did this week's work support reproducibility or deployment?
  A Dockerfile pins the exact package versions (numpy 1.24.0 in my week 4 Dockerfile, now in `exercises/week04-docker/`), so someone else gets the same setup inside the container instead of whatever happens to be installed on their computer. That is the main thing Docker added for reproducibility this week.
- What was most confusing, or most interesting?
  It was straight forward nothing was confusing.
- If someone else opened your repo today, what would help them use this part?
  I have used docstrings in my program which will help them understanding it. 

## 🧭 5. Your Position, So Far

Make sure to first write your peer review before starting this section! This
section should be about ~500 words, and it is a **draft**: you revise it in week
7 as your GenAI Literacy Synthesis. Your position can change in the meantime.

**If you have been using GenAI:**

- **Where you actually are**: how do you use these tools in technical work right
  now? Describe it honestly, without defending it yet.
  Right now, we are at week 4, so far we have learnt Git, Makefile, Ruff, OOP and containers. I used GenAI minly for learning rather then doing everything through it. My goal has been to understand each topic well enough that I can eventually work independently. 
  # Git
  Git is a version control system that helps track changes, recover older version and collaborate with others. I wanted to really understand git, how it tracks changes, how to recover older versions, and how collaboration actually works. So I explored Git using both terminal and we interface. Sometimes some commands will not work and sometimes the git repository is not synced will remote repository. I will ask GenAI to help me with that. I still ran those commands myself and checked the outcome. 
 
  # Makefile
  Makefile is a plain-text file that defines rules for automating taks in a project. It can be used to prepare data, run tests and automate repetetive tasks. I have automated large part of my Git workflow using Makefile. Writing all the code by myself felt slow so used GenAI to generate codes that can automate the whole git workflow. 

  # OOP and pytest
  In OOP we create classes that acts as template for objects. Objects contain parameters and methods. This makes code reusable and allows us to test different objects without rewriting the whole program through pytest. OOP I knew from programming course in pre-master so I was not dependant on GenAI. I did most of the part myself. Mainly the errors appear while importing functions to different programe. Such as No module named 'src'.


- **The pattern**: which kinds of task do you hand over, and which do you keep?
  Is there a line, and can you say what it is made of?
    Mostly I use GenAI for coding taks. In git I did 80% by myself and 20 % from GenAI. Whie Makefile I did almost 90% using GenAI. OOP I wrtoe program all on my own just used GenAI to correct errors while debugging.   
- **One moment of tension**: a specific occasion where you felt the trade-off
  between getting it done and understanding it. What did you do, and would you
  do it again?
    That moment of tension would be when I was using Makefile for automation of git workflow. I did understood the code and how makefile works but for the whole automation process I needed help of GenAI. 
- **What you are unsure about.**
    I am unsure whether the line I currently draw—using GenAI mainly for debugging and automation while writing the core logic myself—is sustainable. As the technical work becomes harder, I worry that the temptation to let GenAI do more of the thinking will grow.

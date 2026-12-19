# 📅 Week 3: Testing, debugging & OOP

## 🛠️ 1. What I Built

- **Summary**: This week was very simple. I had to create a test and unit test it using pytest.
- **Key Tools Used**: Object-Oriented Programming, pytest
- **Artifact Location**: This is the file containing function that will run Text Analysis.
https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/main/src/textanalyzer.py?ref_type=heads
This is the file to Unit Test the Text Analyzer. 
https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/main/tests/test_analyzer.py?ref_type=heads
- **How to Run**:
  - In week 3 we learnt about OOP and Unit Testing. 

# OOP

In OOP we create a class which defines the template and based on the class we can create different objects. Each object have a parameters and methods. This helps in reproducibility since you can create new objects and test new methods without rewriting the whole code. 

# Unit Testing

To test the objects that we have created, we can test them using unit testing.  

# Text Analyzer (OOP)

First I creatd a program text analyzer, which is in the folder src/textanalyzer. 

In this program there is
textanalyzer() = class
tt = textanalyzer() = object
3 methods
1) count_uppercase (It counts uppercase letters) 
2) count_lowercase (It counts lowercase letters)
3) count_spaces (It counts spaces)

So the string is passed as an argument in the object and it will count uppercase, lowercase and spaces in the string. using it's methods.

## How to run

1. In the terminal type python -m src.textanalyzer
2. In the terminal enter the string.
3. It will count and return uppercase, lowercase and spaces in the string.

It will count all the uppercase, lowercase and spas fom that string.

# Unit Testing

I have created a program to test the objects and it's methods. Which is called test_analyzer, in which the string is passed as an argument in from of object textanalyzer in line 3. Then there are 3 tests to test the methods of class textanalyzer.

1) test_upper_count for testing count_uppercase
2) test_lower_count for testing count_lowercase
3) test_spaces_count for testing count_ spaces

## How to run 

1. Go to tests/test_analyzer.
2. In line 3 pass string as an argument of the object. 
3. Put the right answers in all the tests. 
4. In the terminal type pytest -q. 


## 🔍 2. My Exploration

- **What I Investigated Further**: I created my own program called text_anlayzer that take a string as an argument of the aboject and created 3 methods that will count uppercase, lowercase and spaces from that string. 
- **What I tried and what I saw**: My text analyzer is the class `textanalyzer` in `src/textanalyzer.py`. Its methods `count_uppercase`, `count_lowercase` and `count_spaces` each use a simple loop over the characters. I tested them in `tests/test_analyzer.py` with `test_upper_count`, `test_lower_count` and `test_spaces_count`, using the string "Hello World" (2 uppercase letters, 8 lowercase letters and 1 space). In the same week I also added `src/normalize.py` and a `TextNormalizer` class in `src/cleaner.py`, with tests in `tests/test_cleaner.py` that check the token count and that empty text raises an error. When I ran my code I got the import error "no module named source", which I fixed with some help from GenAI (see section 3).

## 🤖 3. Use of GenAI

- GenAI use this week was almost minimal. I had worked with text analyzer and Object-Oriented Programming in the past. So I knoew how to create it. GenAI was used just to correct some errors such as no module named source.

- **What I Asked It To Do**: How to use PyTest? How do I correct my Methods. 

### AI–Reproducibility Connection

- How did your GenAI use (or non-use) affect the reproducibility of your work
  this week?
  Objects are created and tested. That can be done by running commands. If you have alot of tests you can also create makefile to automate and reproduce all the tests. Since we have only one test we can just run by command. So I did not invest in GenAI to investigate on reproducibilty for this week. 
- Would the generated code need extra documentation or verification before
  someone else could rely on it? 
  Yes whoever takes the code needs to understand what is happening but everythng is well documented in the program and portfolio. 
### This Week's Trade-off

- **Efficiency vs. learning**: did GenAI save you time this week? If so, what
  might you have learned by doing it by hand?
  GenAI saved my time by coreecting the errors while making the program and running the tests by using pytest. If I could have done it without GenAI then I would do more research on errors and bu fixes. 
- **If you chose not to use GenAI for something**: I chose GenAI?

## 💬 4. Reflection

- How did this week's work support reproducibility or deployment?
  You could do reproduce the work by adding more methods and tests. For example if you want to count digits you can add a new method called a count_digits and test called test_count digits. You donot have to create the whole program. 
- What was most confusing, or most interesting?
  It was straight forward nothing was confusing.
- If someone else opened your repo today, what would help them use this part?
  I have used docstrings in my program which will help them understanding it. 

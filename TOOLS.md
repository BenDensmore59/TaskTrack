# Developer Tool Exploration

## Tool 1: [pytest-cov]

### What problem does this tool solve?

[The tool provides coverage functionality to view how much of the code base is being represented in the test suite.]

### How did I use it?

[I installed the tool with pip install pytest-cov, and ran the tool with pytest --cov.]

### What did it find, change, or automate?

[I observed that only 36% of my main program file, in my case tasttrack.py, has test coverage.]

### What did I change in response?

[I added a couple more tests for the functions that weren't being represented in the test suite.]

### Before and After

[After adding five tests, my coverage jumped from 36% to 65%, a meaningful increase.]

### Would I use this tool again?

[I think so, it's beneficial to view what functionality could be being left out. I'll say too though that not ALL code needs to be tested; some code just exists to uphold the program's logic.]

---

## Tool 2: [CodeQL]

### What problem does this tool solve?

[Identifies errors and vulnerabilities in the code.]

### How did I use it?

[I navigated to the action tab in my github repo and configured it. I enabled it to run on push, and it did an initial scan of my files. ]

### What did it find, change, or automate?

[Unfortunately it didn't find anything, or at least nothing new populated code-scanning under the security tab.]

### What did I change in response?

[I reran the action in case it didn't catch something the first time around; still no vulnerabilites found. I did nothing else.]

### Before and After

[I took a screenshot of my repo without any configurations under actions, and another after I configured CodeQL.]

### Would I use this tool again?

[I would use this tool again, despite the tool not providing any insight this time around. I've worked with this tool before on a prior ICA and it caught vulnerabilities in that code base.]

---

## Overall Reflection

Which of the two tools provided the most value to your project, and why?

In this case, pytest-cov mainly because CodeQL didn't find any errors or vulnerabilities in the code. On average though I'm picking CodeQL to be the universally more valuable tool. 
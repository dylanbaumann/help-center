# Workshop Notes

## Coderabbit.yml File
There were a few issues with this file
- When copy/pasting from the PDF, the file had all of its indentation removed, which I rebuild manually. 
- The actual content of the yml file itself had multiple syntax issues, stemming from the "reviews" property being accidentally left on the Comment line, which caused some cascading syntax errors for all immediate properties below it (auto_review, enabled, etc).
	- both `auto_review` and `path_instructions` must be immediate children properties of `reviews`. 
	- To fix this, the `reviews` and `auto_review` properties need to be on their own lines, with `auto_review` nested below `reviews` along with `path_instructions`, then the remaining properites such as `enabled` and `drafts` get nested within `auto_review`.
- The "instructions" property needs its colon escaped in order to process correctly. 

# CodeRabbit's PR Review
a. What review comments did CodeRabbit make?
	- It made multiple comments, with what appears to be an Overview (including a summary of the PR and a high-level overview of security impacts), then it makes individual comments on each of the PR's files whenever a potential improvement is discovered, such as clarity improvements, syntax issues, or any potential regressions.
b. How did the .coderabbit.yaml configuration influence CodeRabbit’s review?
	- For one, the review doesn't run until you get the syntax of the yml file correct. 
	- Then there are two influences that were apparent to me:
		- The `tonal_instructions` force the review to reduce the explaination to just a few sentences, as well as always including a suggested fix, even if the "fix" outputs a suggested prompt.
		- The `instructions` property tells CodeRabbit what kind of issues to look for, such as missing docstrings or edge cases that could cause the python script to stop working in niche situations. All actional comments relate back to this, which does raise a question on whether coderabbit would catch larger issues, if it wasn't explicitly defined in the Instructions property.
c. Asking for further insights on an Actionable Comment
	- I asked it to explain the issue with Python Funcitons and docstrings, telling it to assume I'm unfamilair with the concept entirely.
	- It poliely explained what the jargon meant, explained how my code differed from the expected syntax, and then demonstrated what the 'fixed' outcome would look like. Very enjoyable response.
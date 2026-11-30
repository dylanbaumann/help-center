# Merge Conflict notes
1. One thing I'm noticing is that CodeRabbit is a bit slow, even for simple files like a 10-line python script (taking multiple minutes to complete a review).
2. CodeRabbit cannot handle the merge conflict by itself unless it has write-access to the branch (which I had restricted out of habit). I ended up using Coderabbit to product the final file, which I then merged manually. 
	- Note: when using the `copy` feature from the Coderabbit agent, it includes markdown formatting (```python```) wrapped around the displayed output, which I would report to Engineering as a bug with the product itself since this is likely not intentional.
3. 

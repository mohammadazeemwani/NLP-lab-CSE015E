help:  ## Display this help
	@awk 'BEGIN {FS = ":.*##"; printf "\nUsage:\n  make \033[36m<target>\033[0m\n"} /^[a-zA-Z0-9_.%-]+:.*?##/ { printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2 } /^##@/ { printf "\n\033[1m%s\033[0m\n", substr($$0, 5) } ' $(MAKEFILE_LIST)

.PHONY: 1 2 3 4 5 6 7 8 9 10 11 12
# What is .PHONY ? => https://stackoverflow.com/questions/2145590/what-is-the-purpose-of-phony-in-a-makefile

##@ Experiments 

1: ## Tokenizing words and Sentences, Stemming and Lemmatization Using NLTK
	@uv run labs/tokens.py

2: ## Stop Word Removal Using NLTK
	@uv run labs/stop.py

3: ## Parts of Speech Tagging using NLTK
	@uv run labs/pos.py

3.2: ## Parts of Speech Tagging using spacy
	@uv run labs/pos2.py

4: ## Named Entity Recognition
	@uv run labs/ner.py

5: ## Text Modelling Using Bag of Words
	@uv run labs/exp5.py

6: ## Text Modelling Using TF-ID
	@uv run labs/exp6.py

7: ## Building Character N-Gram Model
	@uv run labs/exp7.py

8: ## Building Word N-Gram Model
	@uv run labs/exp8.py

9: ## Latent Semantic Analysis in Python
	@uv run labs/exp9.py

10: ## Utilizing Consumer Complaints Dataset for Complaint classification using NLP
	@uv run labs/exp10.py

11: ## Explore NLP models on Email Spam Detection.
	@uv run labs/exp11.py

12: ## Explore NLP models on Disaster Tweets.
	@uv run labs/exp12.py

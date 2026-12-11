help:  ## Display this help
	@awk 'BEGIN {FS = ":.*##"; printf "\nUsage:\n  make \033[36m<target>\033[0m\n"} /^[a-zA-Z0-9_.%-]+:.*?##/ { printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2 } /^##@/ { printf "\n\033[1m%s\033[0m\n", substr($$0, 5) } ' $(MAKEFILE_LIST)

.PHONY: 1 2 3 4 5 6 7 8 9 10 11 12
# What is .PHONY ? => https://stackoverflow.com/questions/2145590/what-is-the-purpose-of-phony-in-a-makefile

##@ Experiments 

live: ## live.py | this file will be for running programs in live demo
	@uv run labs/live.py

1: ## tokens.py | Tokenizing words and Sentences, Stemming and Lemmatization Using NLTK
	@uv run labs/tokens.py

2: ## stop.py | Stop Word Removal Using NLTK
	@uv run labs/stop.py

3: ## pos.py | Parts of Speech Tagging using NLTK
	@uv run labs/pos.py

3.2: ## pos2.py | # Parts of Speech Tagging using spacy
	@uv run labs/pos2.py

4: ## ner.py | Named Entity Recognition
	@uv run labs/ner.py

5: ## bow.py | Text Modelling Using Bag of Words
	@uv run labs/bow.py

6: ## tfidf.py | Text Modelling Using TF-IDF
	@uv run labs/tfidf.py

7: ## char.py | Building Character N-Gram Model
	@uv run labs/char.py

8: ## word.py | Building Word N-Gram Model
	@uv run labs/word.py

9: ## lsa.py | Latent Semantic Analysis in Python
	@uv run labs/lsa.py

10: ## complaints.py | Utilizing Consumer Complaints Dataset for Complaint classification using NLP
	@uv run labs/complaints.py

11: ## spam.py | Explore NLP models on Email Spam Detection.
	@uv run labs/spam.py

12: ## tweets.py | Explore NLP models on Disaster Tweets.
	@uv run labs/tweets.py

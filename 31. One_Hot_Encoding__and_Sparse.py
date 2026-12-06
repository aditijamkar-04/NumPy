
# ============================================================
# 15. ONE-HOT ENCODING AND SPARSE REPRESENTATION
# ============================================================
import numpy as np

# Sentence:
# "I love NLP"
#
# Vocabulary:
# ["I", "love", "NLP"]
#
# One-hot vectors:
#
# I    = [1, 0, 0]
# love = [0, 1, 0]
# NLP  = [0, 0, 1]
#
# Matrix representation:
#
# [[1, 0, 0],
#  [0, 1, 0],
#  [0, 0, 1]]
#
# One-hot encoding creates vectors whose dimensions
# depend on the vocabulary size.
#
# For a large vocabulary, most values are zero.
# Such a matrix is called a sparse matrix.

sentence = "I love NLP"

words = sentence.split()

vocabulary = sorted(set(words))

one_hot_vectors = np.eye(len(vocabulary), dtype=int)

print("\nSentence:")
print(sentence)

print("\nVocabulary:")
print(vocabulary)

print("\nOne-Hot Encoding:")
print(one_hot_vectors)


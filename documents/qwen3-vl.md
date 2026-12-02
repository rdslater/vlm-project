# About qwen3-vl

https://arxiv.org/abs/2511.21631

First off qwen-3l is a Vision Langauge Model (VLM).  Tradiational Large Language Models use a transformer decoder architecture (see the original attention is all you need paper or the Chat-GPT paper--need to find the name for it and link).  A VLM inserts an image as a sequence of patches so in essence an image is chopped up and split into patches (aka "words") and inserted into the LLM.  However pixel patches are words.  Words themselves are not words.  In a normal LLM, a "word" or token is transformed into a vector  and those words a fixed--disecrete.  No two image patches are quite the same.  Some what happens in a VLM is that each patch is encoded to a vector.  So rather than discrete lookups for words, the encoder produces a vector.  

So which encoder does qwen use?  It uses Google Minds SigLIP2 Encoder--itself a Vision Transfomer (https://arxiv.org/abs/2502.14786).  The LLM it uses is fairly standard.


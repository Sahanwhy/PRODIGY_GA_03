# 🤖 Markov Chain Text Generator

Welcome to the Markov Chain Text Generator! This is a fun, lightweight Python project that can "read" any text you give it and then write its own original sentences that sound suspiciously similar to the original author.

## 👋 What's going on here?

Have you ever noticed how your phone's keyboard suggests the next word you might want to type? This project does something very similar using a concept called a **Markov Chain**.

Instead of using complex AI or massive neural networks, this script uses a surprisingly simple rule: **"Given the word I am looking at right now, what word is most likely to come next?"**

Because it only looks at the *immediate previous word* to guess the next one, we call this a "first-order" Markov Chain. 

## 🛠️ What do you need?

- Just **Python 3**. That's it! 
- We built this entirely from scratch using standard Python so you don't need to download or install any heavy machine learning libraries (like `markovify`). It's all native, fast, and easy to tweak!

## 📂 What's in the box?

- `markov_generator.py`: The magic script. This is where the code lives.
- `sample.txt`: Your source material. Right now, it's filled with some text about Artificial Intelligence, but you can delete all that and paste in anything you want—song lyrics, Shakespeare, your favorite recipes, or even your own text messages!
- `README.md`: You're reading it!

## 🚀 How to use it

1. Make sure you have some text saved in `sample.txt`. The more text you provide, the better the results will be!
2. Open your terminal or command prompt.
3. Run the script by typing:

```bash
python markov_generator.py
```

4. Sit back and watch it generate 100 brand new words based on your text.

## 🧠 How does the code actually work?

If you're curious about what happens behind the scenes when you run the script, here's the plain-English breakdown:

1. **Reading time**: The script opens `sample.txt` and chops the whole thing up into individual words.
2. **Learning habits**: It goes through the words one by one and takes notes. For example, if it sees the phrase *"peanut butter and jelly"*, it learns that the word *"butter"* often comes after *"peanut"*, and *"and"* often comes after *"butter"*. It builds a massive dictionary mapping every word to a list of words that usually follow it.
3. **Writing**: 
   - It closes its eyes and randomly picks a starting word.
   - It checks its notes to see what usually comes next and randomly picks one of those options.
   - It repeats this step over and over, hopping from word to word until it has written exactly 100 words.

Give it a try and see what kind of weird and wonderful text you can generate!

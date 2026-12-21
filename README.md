# Elementle

A Wordle style guessing game for the periodic table that you can play in your terminal!

<p align="center">
  <img src="https://img.shields.io/badge/python-3-blue" alt="Python 3">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT license">
  <img src="https://img.shields.io/badge/dependencies-none-brightgreen" alt="No dependencies">
</p>

<p align="center">
  <img src="assets/Elementle.png" alt="Elementle screenshot" width="600">
</p>

A mystery element is randomly chosen, and you get 8 guesses to figure out which one it is. After every guess, you see how its properties compare to the mystery element.

## 🎮 Play it

You only need Python 3. Run this from the project root:

```
python elementle.py
```

## 🧪 How to play

Type the name of any element, like `sodium`, and the game shows you a row of hints:

| Column | What it tells you |
| --- | --- |
| Number | The atomic number of your guess |
| Group | Which column of the periodic table it's in |
| Period | Which row it's in |
| Type | Metal, nonmetal, or metalloid |
| State | Solid, liquid, or gas at room temperature |

The colors and arrows work like this:
- 🟢 **Green** means your guess matches the mystery element for that property
- ⚪ **Gray** means it doesn't
- **↑** means the element's value is higher than your guess
- **↓** means it's lower

So if your guess shows `Group 1 ↑`, the mystery element is somewhere to the right of the first column.

If you type something that isn't an element the game knows, it just asks again without using a guess.

## 💭 Why I made it

I wanted to build something fun in a few hours using stuff I already know from chemistry class, so the project is mostly about turning a periodic table into a puzzle. Some ideas I might add later are more elements, accepting chemical symbols (`Na`), and a streak counter.

## 📄 License

MIT. See `LICENSE`.
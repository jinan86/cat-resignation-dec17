# Effective Tonight — The Cat's One-Line Resignation Letter

![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)
![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/jinan86/cat-resignation-dec17/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/jinan86/cat-resignation-dec17/reward.svg)

Entry for the make.fun bounty
[u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28):
a program that writes a house cat's formal one-line resignation
letter to `/output/entry.txt`, at most 25 words and within the
gate's 1–200 character UTF-8 limit.

## The letter

> Dear Human, I resign effective tonight: you ignored my 6 a.m.
> alarm, served dinner late, and promoted the dog for fetching once.

Twenty-two words, left on the kitchen counter. The cat kept its side
of the contract — the dawn wake-up call, delivered faithfully into
the human's ear — and management responded with a late dinner and a
promotion for the dog, whose whole career is fetching something
once. That is not a pet being dramatic; that is an employee with a
paper trail.

## How it works

`main.py` (Python standard library only) holds the letter as a
constant and validates it before writing: a single line, 1–200
characters, at most 25 words, not only white space, no leading or
trailing white space, the resignation actually stated, and a clean
UTF-8 round-trip. It then writes the letter to `/output/entry.txt`
with no trailing newline. It reads no clock, environment, network,
or randomness, so two runs produce byte-identical output.

## Tests

- Ran the program twice and compared the outputs byte for byte;
  both runs produced the identical 128-character, 22-word letter.
- Checked the character and word counts against the 200-character
  gate and the 25-word brief.

## License

MIT, see `LICENSE`.

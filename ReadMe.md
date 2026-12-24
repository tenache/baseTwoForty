ReadMe
# Base 240 
Just use the **function** base240(x), with x being a decimal number, and you'll get my idea of a new type of numeric system. 
Heads up, `base240(240) == [['1'], ['0']]`. It gives you a list of ... let's call them "digits". Each digit can in turn have multiple digits, so from now on 
I'll distinguish them by calling them **DIGITS**. To avoid confusion, 
it prints out each **DIGIT** on a separate line, so 240 will be printed out as:
1
0
The reason for this, is that there is not actually a single symbol for each value from 1 to 240. In stead, there is are symbols from 1 to 20, and
then a different symbol for each of 20, 24, 30, 40, 48, 60, 80 and 120. **DIGITS** are obtained by summing symbols in a single line (or in a single element of the list which
`base240()` returns). **DIGITS** are the same as decimal or binary or hexagesimal digits. So, for example, 361 = 240 + 120 + 1. So, in this case the program will print:
1
(symbol for 120)(space)1

... and it will return the list:
[['1'], [(symbol for 120), '1']]

## Try it
Open `index.html` in a browser: type a number, a fraction or a sum and see it in base 240, or build a base 240 number and read it back. In the terminal, run `python Main.py`.

## Fractions
The eight special symbols are each a neat piece of 240: 120 is 1/2, 80 is 1/3, 60 is 1/4, 48 is 1/5, 40 is 1/6, 30 is 1/8, 24 is 1/10 and 20 is 1/12. So after a point, each of those fractions is a single symbol. From 1/2 to 1/12, only 1/7 and 1/11 repeat forever (in base 10, six of them do).

`text240.py` writes and reads all of this as text, exactly: `toText(Fraction(1, 3))` and `fromText('A / 1')`. **DIGITS** are separated by `/`, the point is `.`, and a part that repeats forever goes in brackets.

## Tests
`python -m unittest discover tests` and `node --test tests/test_base240.js` (it needs Python too: it checks that both versions write the same thing).

## Why 240?
You might be thinking I pulled 240 directly out of my ass. And although I do love pulling numbers out of my ass, I actually have a reason for 
this base. 240 is a highly composite number, and as such, it is great for dividing! This video got me thinking about it: [Video on English coinage](https://www.youtube.com/watch?v=R2paSGQRwvo). Also, this video [Video on number systems](https://www.youtube.com/watch?v=l4bmZ1gRqCc&t=343s), and 
this one [Video on cuneiform numbers](https://www.youtube.com/watch?v=RR3zzQP3bII), and this one: [Video on base 12](https://www.youtube.com/watch?v=U6xJfP7-HCc) got me thinking on number systems in general. For most of humanity, most people were illiterate. Did they really think of numbers in a decimal way? Shure, we get it beating into us because that's how we write numbers, but how about people who didn't write their numbers. They still had to buy and sell things, they still had to do everyday maths. How did they manage it? My suspicion, is that this system of 240 helped, and it might not have meant anything to them that it wasn't a round number. My program here is a very lazy attempt to capture how their heads might have processed maths. 
Or, it's just another side project helping me learn how to code, whatever. 

##Colaboration
Please, if you kind of liked the idea, run with it. Frankly, I'm a newby at coding, so you could probably find more elegant ways to do the same thing. Honestly, I don't think it's useful, but it might be fun. 
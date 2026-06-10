# M3_HW2

## Page 1

## Microeconomics III (4,202) - Problem Set 2

Instructions: You are encouraged to work on this homework collaboratively and to make good use of the course tutorials. You will not hand in your answers or notes. Instead, you will complete a graded 'homework checkup' before the due date. The checkup contains very similar questions with new numbers, with slight modification to adapt it to the canvas format. The checkup has a time limit and is to be solved individually, using your own notes for reference and speed.

After you complete the checkup, you will get access to detailed feedback on canvas that explains the best approach. However, you will not receive separate solutions for the questions printed here.

1. Show that for β &gt; 0 , the VNM preference with utility index

<!-- formula-not-decoded -->

displays decreasing absolute risk aversion.

2. Elias uses the exponential utility index

<!-- formula-not-decoded -->

- (a) This utility index is also called 'constant absolute risk aversion' (CARA). Explain why, by linking it to the Arrow-Pratt measure of absolute risk aversion.
- (b) Consider a binary gamble that returns ¯ x with probability p and x otherwise. Show that Elias' decision to accept or reject this gamble does not depend on his initial wealth level w .
- (c) Assume Elias is indifferent between gaining $7 and a 50-50 gamble of gaining either $0 or $21 . Show that Elias prefers a sure gain of $8 to a lottery where he gains $1Mio with probability 0 . 4 (and nothing otherwise)! 1 Hint: You may need to use a numerical solver at some point.
3. (Utility calibration) Sally is indifferent between getting $180 for sure and accepting a lottery that returns $260 in 20% of the cases and $130 otherwise. Similarly, she is indifferent between getting $170 for sure and accepting a coin-flip that yields $180 if the coin comes up heads and $130 otherwise. She is also indifferent between getting $130 for sure and accepting a lottery that returns $170 in 30% of the cases and $110 otherwise. Assume Sally is a vNM expected utility maximizer and likes having money. 2
- (a) What do these observations tell you about her utility index u ?

1 This example is taken after Hansson (1988).

2 Formally, if x &gt; y , then Sally prefers δ x to δ y .

## Page 2

- (b) What is Sally's preference over the two lotteries

<!-- formula-not-decoded -->

- (c) Steve wants to know whether Sally exhibits increasing or decreasing risk aversion. Answer Steve's question as good as you can. (Given your limited observations, it may well be that you cannot give him a definite answer. If so, explain what data limitations you are facing.)
4. Download the excel sheet 'RationalRachel.xlsx". In it, you get to know rational Rachel. She lives in the curious town of Randomville, where restaurants only serve three types of food, X = { pizza , sushi , burrito } . Instead of letting customers choose their dish, restaurants however serve random meals to each guest, drawn according to a lottery p ∈ ∆ X that is published on their door.

The excel sheet is set up so that you can enter any meal lotteries and observe Rachel's choices. However, you do not get to see how or why she makes those choices. The only thing you know is that she's perfectly rational, and so her choices can be described using a vNM-expected utility function

<!-- formula-not-decoded -->

for some utility index u ( · ) .

In this exercise, you take on the role of an experiment designer who wants to calibrate the vNM utility model to Rachel's choices.

- (a) In your own words, describe a strategy that allows you to identify a utility index u ( · ) that describes Rachel's choices. 3 Then play around with the excel sheet until you find a utility index that matches Rachel's choices.
- (b) Is the utility index that you just found unique? If yes, why? If not, describe another utility index that generates the same behavior.

Optional Exercises (with solutions). The following exercise(s) will not be included in the graded homework checkup. The material is nevertheless relevant for the final.

1. To illustrate why unknown probabilities make interpreting choices more difficult, consider the following three observed choices.

<!-- image -->

## Page 3

- (a) If probabilities are objective as in the first observation, what can you conclude?

Answer: This is a risk-loving individual who prefers the lottery over a certain gain of the same expected value.

- (b) In the second observation, the outcome instead depends on the weather. Since the weather has unknown probabilities, at least two different factors could be driving the preference. What are they?

Answer: This decision could be driven by the decision maker's risk attitude (she is risk loving) and the subjective belief regarding the likelihood of rain (she believes that rain is very likely).

- (c) In the last observation, the person gets either a one-day rental for an umbrella or $50. Note that the outcome is now independent of tomorrow's weather: The person gets an umbrella for sure, or $50 for sure. Can we therefore conclude that the person values a day of umbrella ownership at more than $50?

Answer: Not necessarily, because the value of an umbrella itself depends heavily on the weather forecast. So the probability that I assign to sunny weather may not change my outcome (I get an umbrella) but my utility from it (I don't care for an umbrella if it's dry). That is, my utility itself may be state dependent, and then all of a sudden the probability of each branch is important again.

For a concrete example, suppose that I would pay $80 for an umbrella in a downpour when I'm walking to a job interview. In that case, I prefer the left gamble as long as I think that rain is sufficiently likely (and I can't get any cheaper umbrellas, of course).

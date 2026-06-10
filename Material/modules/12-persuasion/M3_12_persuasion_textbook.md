# M3_12_persuasion_textbook

## Page 1

## Information Design

Michèle Müller-Itten ∗

## 1 Why Information Matters

Over the past few weeks, we have seen that information asymmetry can have huge effects on market outcomes even in otherwise 'simple' markets. When one party knows something that another party does not (but cares about), this can create inefficiencies. For example, adverse selection can prevent the sale of high-quality goods even when there would still be gains from trade at all quality levels, signaling can waste resources on unproductive activities, moral hazard can prevent a mutually beneficial effort, and contracts may be incomplete because not all relevant facts are verifiable in court. In summary, information asymmetry often shrinks the surplus that can be gained from an economic interaction.

Together, the two observation raise a different question: Suppose that one party can control what the other person learns. Should the informed party reveal everything, reveal nothing, or could they do even better with strategically chosen partial information?

Information asymmetry also affects who receives the remaining surplus. In insurance markets with a monopoly, for instance, a high-risk individual earns an information rent relative to a public-information benchmark. So although the total surplus might be smaller, part of it now goes to the (high-risk) agent whereas before it all went to the monopolist in the benchmark.

If we dig further into this topic, a lot of questions start to matter: Can this party perhaps learn some information privately and pass on only part of the information? Is the communication in the end just 'cheap talk' (the sender can say anything and statements are not automatically credible) or based on hard evidence (which can be withheld but not falsified)? Is the information acquisition costly? Does the information-gathering strategy have to be determined 'at once', or can potentially more information be sought later depending on what an initial inquiry reveals?

To conclude our course, we focus on one particular setting of information design, known as Bayesian Persuasion. It is, if you want, a particularly 'honest' case of information design. One party gets to select the signal-generating technology, but the signal's message is publicly revealed to both parties, so there is no deception and no asymmetric information at any point in this game. So you might wonder: Is it even real power to control the structure of a public signal?

## 2 Bayesian Persuasion

## 2.1 Generic Setup

There are two players:

- The sender has the ability to choose an information structure.
- The receiver observes the resulting signal and chooses an action.

∗ ChatGPT-5.5 was used to convert my own notes into a first draft and to help with editing and translating. All errors are my own responsibility - please alert me if you find typos, so I can update the notes.

## Page 2

The timing is as follows:

1. Nature draws a state i ∈ I = { 1 , ..., I } according to a common prior belief π .
2. The sender picks a state-dependent signal S = ⟨ S, q ⟩ for free. Here S is the set of possible signal realizations, and q i ( s ) is the probability of signal s when the true state is i .
3. Both agents observe the signal realization s ∈ S and update their belief to π s according to Bayes' rule.
4. The receiver chooses an action a ∈ { a 1 , ..., a n } .
5. Both agents receive a payoff that depends on the state and the action, u S ( a, i ) for the sender and u R ( a, i ) for the receiver.

A signal structure can be very informative, completely uninformative, or anything in between. For instance, full information revelation happens when the signal reveals the state exactly, as in

̸

<!-- formula-not-decoded -->

No information is revealed when the signal always sends the same message, say S = { 0 } , where

<!-- formula-not-decoded -->

If the sender's and receiver's preferences were fully aligned and they always want the same action, u S = u R , full information is trivially optimal (just as more information is always weakly beneficial in a single-decision-maker context). If their preferences were exactly opposed (situations also known as zero-sum games), any benefit to the receiver comes at the cost of the sender, and the sender typically prefers to reveal no information.

To make the interactions between the two parties more interesting, Bayesian persuasion studies the middle ground where there is a partial interest conflict. Because sender and receiver preferences agree in some states and disagree in others, the sender can use information design to influence the receiver's action.

Remark. Bayesian persuasion is rational and honest. It does not involve deception. The sender commits to an information structure, and the receiver understands that information structure. Once a signal is realized, the receiver directly observes it and updates his belief rationally, by applying Bayes' rule (hence the name!).

So as you think of applications, keep in mind that the sender cannot first wait for the signal's message to be realized and then destroy or withhold some information. Instead, the sender chooses what kind of investigation, experiment, or test will be conducted. The information may be partial, but it is not false or misleading. Both parties understand exactly what the signal-generating process is.

## 2.2 Courtroom example

One setting that approximates this environment well is that of a courtroom, which is also the motivating example in the seminal paper by Kamenica and Gentzkow [KG11].

The judge then chooses whether to acquit or convict.

A prosecutor wants to convince a judge that a defendant is guilty. The prosecutor can choose how to investigate the case: whom to subpoena, what forensic tests to run, and what questions to ask an expert witness. However, the prosecutor must report the full outcome of the investigation even if it contains exculpatory evidence. In other words, the prosecutor has a lot of leeway in how to structure the fact-finding mission, but he is not allowed to withhold any findings based on the results.

## Page 3

States, Actions, Payoffs. There are two possible states:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

The judge chooses one of two actions:

<!-- formula-not-decoded -->

The judge wants to choose the correct action. The judge's payoff is

<!-- formula-not-decoded -->

Thus the judge gets payoff 1 for acquitting an innocent defendant or convicting a guilty defendant, and payoff 0 otherwise.

The prosecutor wants conviction regardless of the true state:

<!-- formula-not-decoded -->

The Judge's Decision Rule. When deciding to acquit or convict after hearing some generic message 'm', the judge compares expected utility of his two options. He hands down a conviction if and only if

<!-- formula-not-decoded -->

This is intuitive: If the posterior likelihood of guilt is more than 50%, the judge convicts. If it is below, he acquits. If it is exactly equal to 50%, he is indifferent.

Candidate Investigations. While the original paper considers all possible information gathering technologies, we will contend ourselves to comparing only four concrete scenarios. By keeping the prosecutor's choice discrete, this is essentially an application of tools that we have already developed, and we can get most of the economic insight without requiring any new tools.

- Option 1: No information. Suppose the prosecutor chooses a signal that always produces the same message, denoted 'x':

<!-- formula-not-decoded -->

Since both guilty and innocent defendants generate the same message with probability one, the signal contains no information. The judge's posterior remains equal to the prior:

<!-- formula-not-decoded -->

This is below 0 . 5 , so the judge always acquits .

The expected payoff of the judge is 0 . 7 , because the judge is correct whenever the defendant is innocent - which happens with probability 0 . 7 . The expected payoff of the prosecutor is 0 , because the judge never convicts.

The common prior is

## Page 4

- Option 2: Full information. Suppose the investigation perfectly reveals the state:

<!-- formula-not-decoded -->

The message 'g' occurs only when the defendant is guilty, and the message 'i' occurs only when the defendant is innocent. Hence the posteriors are degenerate,

<!-- formula-not-decoded -->

In particular, the judge convicts after every message 'g' (since 1 &gt; 0 . 5 ) and acquits after every message 'i' (since 0 &lt; 0 . 5 ).

The judge is always correct and his expected payoff under this information structure is 1 . The prosecutor on the other hand receives payoff 1 only if a conviction happens, which happens precisely when message ' g ′ is sent, which in turns happens exactly when the defendant is guilty. As we already know, the defendant is guilty with probability 0 . 3 , so the prosecutor's expected payoff is 0 . 3 .

- Option 3: Symmetric Suggestive Evidence. Suppose the prosecutor gathers suggestive evidence, as by choosing a signal that returns 'the right label' with high probability,

<!-- formula-not-decoded -->

Since probabilities sum to one in each state, this also implies that

<!-- formula-not-decoded -->

To determine what the judge does after each message, we again need to find his posterior beliefs. This time, both messages are possible in either state, and it is worth formally employing Bayes' rule:

<!-- formula-not-decoded -->

Let us start with the denominator, the overall probability of hearing message 'g'. By the Law of Total Probability,

<!-- formula-not-decoded -->

We can now combine this with what we already know about the signal structure and the ex-ante likelihood of guilt to obtain

<!-- formula-not-decoded -->

Since 0 . 632 &gt; 0 . 5 , the judge convicts after message 'g'.

Similarly, message 'i' occurs with probability

<!-- formula-not-decoded -->

and leads to posterior

<!-- formula-not-decoded -->

Since 0 . 097 &lt; 0 . 5 , the judge acquits after message 'i'.

The judge's expected payoff is the probability-weighted average of being correct after each message:

<!-- formula-not-decoded -->

The prosecutor receives payoff 1 only when the judge convicts. Conviction occurs exactly after message 'g', which has probability 0 . 38 . Therefore the prosecutor's expected payoff is

<!-- formula-not-decoded -->

## Page 5

## · Option 4: Asymmetric Partial Evidence

Now suppose the prosecutor chooses a more asymmetric signal:

<!-- formula-not-decoded -->

Thus guilty defendants always generate message 'g', while innocent defendants generate message 'i' with probability 0 . 6 and message 'g' with probability 0 . 4 .

As above, we compute the marginal probability for each message and the resulting posterior: 1

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Since 0 . 517 &gt; 0 . 5 and 0 &lt; 0 . 5 , the judge convicts after message 'g' and acquits after message 'i'.

The judge's expected payoff is the probability to 'do right' in each case,

<!-- formula-not-decoded -->

The prosecutor's expected payoff is simply the probability of conviction, which happens exactly after message 'g',

<!-- formula-not-decoded -->

If we compare across all four information regimes, we reach the conclusion that the prosecutor prefers Option 4. This signal pools all guilty defendants with some innocent defendants, generating just enough suspicion after message 'g' to make conviction optimal.

Less surprisingly, the judge prefers Option 2, where the full information allows him to do the right thing in each instance, and the defendant presumably prefers Option 1 since it leads to an unconditional acquittal.

Equilibrium. Since the prosecutor is the one choosing the signal, his preference is the relevant one. Among our four information structures, that is the last option. If we considered even more signals (as in Kamenica and Gentzkow [KG11]), we would find that the prosecutor's overall favorite structure is very similar to this, except it leaves the judge exactly indifferent after message 'g'. We can summarize the prosecutor's reasoning as follows: The judge convicts whenever the posterior is at least 0 . 5 . How do you send message 'g' as often as possible while making sure that we maintain Pr( g | 'g' ) ≥ 0 . 5? - The answer is to dilute the message with 'just enough' innocent defendants, in which case the prosecutor can achieve a maximal conviction rate of 60%.

This means that we might end up filling half the prison with innocent people despite the fact that:

Whether we consider the 'globally optimal' information structure with a conviction rate of 60% or our 'best of four' structure with a slightly lower conviction rate of 58%, both stand in a stark contrast with the overall true guilt rate of 30%!

- It is common knowledge that only 30% of defendants are guilty.
- There is no lying or deception in the legal system.

1 The last calculation is almost an overkill: The judge knows message 'i' is generated only for innocent defendants, so hearing that message establishes innocence beyond any doubt.

## Page 6

- The judge wants to do the 'right' thing to the best of his ability.
- Nobody has any cognitive biases.

That's the power of information design.

## References

- [KG11] Emir Kamenica and Matthew Gentzkow. 'Bayesian Persuasion'. In: American Economic Review 101.6 (2011), pp. 2590-2615. url : http://www.aeaweb.org/ articles?id=10.1257/aer.101.6.2590 .

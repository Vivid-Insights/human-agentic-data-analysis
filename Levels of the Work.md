# Levels of the Work

How I moved between the levels while building an agent for fitting dynamical systems to social data, and using it to look again at democracy and income. The segments are in the order they happened, taken from [[Session Notes - Building a Specialised Statistical Agent]]. Quotes are my prompts as I typed them.

![[framework_levels_nested.png]]

The four levels of the picture, from the street up, plus a fifth that the picture leaves out:

| Level                          | What it is about                                                                                  |
| ------------------------------ | ------------------------------------------------------------------------------------------------- |
| The problem                    | The data and the question in front of us: democracy, income, the years, the countries             |
| How the agent helps            | What the agent does inside a step (reading papers, finding data, laying out options, checking), and the instructions that shape it, changed by any message beginning FRAMEWORK |
| How the framework is organised | How the instruction files are organised, which documents exist and what each is for, and how the work is saved on GitHub |
| How you see the field          | My view of what good analysis is, and what this kind of research is for                           |
| Watching the work              | Keeping notes on the other four, which changes what gets noticed: a dream within the dream        |

Many segments move between levels: something begins at one level and changes another. An arrow (->) marks the move, from where it began to where it ended up.


## 1. Declared that the agent does one method only

- **What I did:** One method only: dynamical systems on country-level data.
- **Level:** How the agent helps
- **Interaction:**
  > FRAMEWORK … I am going to build agents specifically suited to reading in world bank data, building a dynamical system to describe change in this data and writing a short summarising report. We will keep a lot of the steps but we will only use a well-defined set of methods which we now set up

## 2. Started from a result I already knew

- **What I did:** Replicate my own 2013 paper first.
- **Level:** The problem 
- **Interaction:**
  > I have a series of papers I co-authored with Shyam Ranganathan about this question. Bring these across. We will start by replicating the first of these. Another relevant document is the Happiness report which serves as a template for how we would like to write up and present our work.

  > What is in Ranganathan2013_Bayesian_approach.pdf

  > Lets start with the 2013 article.

  The agent read the paper and listed what it leaves unstated: the units and log base of GDP, the prior ranges, how a term like $1/D$ behaves when democracy is zero, and the number of observations.

## 3. Set the standards: where data comes from, and what inference means

- **What I did:** World Bank data, and Bayesian and likelihood inference.
- **Level:** The problem -> How the agent helps
- **Interaction:**
  > Yes. And FRAMEWORK Is this data in "Our World in Data". Maybe that would be the best source

  > FRAMEWORK Actually, World Bank should be standard.

  > This interval question? We are going to use a Bayesian approach so that should cover interval estimation?

  > Lets do 2. I want to build about the likelihood approach. FRAMEWORK remember that a Bayesian and likelihood approach is to be kept here.

## 4. Decided the model by asking how the whole series of papers did it

- **What I did:** The model chosen from the whole series of papers.
- **Level:** The problem
- **Interaction:**
  > Lets do prior range as Normal. It is on a log base. And yes the rescaling. Check the zeros. Use countries you have. 13 terms.

  > Do the other papers use inverse terms?

  > But do the inverse terms ultimately fit well in papers

  > I think we add 1/2. So 1/(1/2+D)

  > Actually, I decided to drop 1/D

  The agent tabulated every selected equation in the series. Inverse terms are often selected, but always dividing by a variable that never reaches zero, such as GDP or child mortality. No reported democracy equation has democracy in a denominator.

## 5. Turned every detour into a rule, and named the central idea

- **What I did:** Lessons into rules, and one standard model.
- **Level:** How the agent helps
- **Interaction:**
  > Thats good. But What rules are in FRAMEWORK next time we choose data and are there any rules we should drop

  > Looks good. The main thing is that we should be able to specify a question or variables and it suggests what model and method is used. This is the big difference. We always go for this dynamical system

  The missing-value codes, the zeros and the scaling each became a rule. The central idea became a standard proposal the agent makes at the start of every analysis.

## 6. Made the notes a level of their own

- **What I did:** Notes as a level of their own.
- **Level:** Watching the work
- **Interaction:**
  > I realised I need full notes on what we have done in this session. I am going to use this in a video to explain the method of building a specialised statistical agent. So make full notes.

  > As you make the notes keep the picture in mind … These are meta levels (think Inception) for how we work. The leeping of these notes is also a meta level

  > So keep the notes focussed on how we work both with the replication problem, creating the agent and using the replication to set up a very solid specific framework.

## 7. Made the report stand alone as an investigation

- **What I did:** A report that stands alone.
- **Level:** How you see the field -> The problem
- **Interaction:**
  > FRAMEWORK So we won't always be doing replication. In the furture we will use this approach to look at dynamic relation between variables

  > I want the introduction to stand alone as if it is an investigation into the problem.

  > FRAMEWORK … I am not intrested in the report about the accuracy of replication because I want to use it more as a template when its done. So it shouldn't mention replication at all or it will confuse the way the agent works.

## 8. Questioned the figures until they spoke in the reader's units

- **What I did:** Figures in the reader's units.
- **Level:** How the agent helps
- **Interaction:**
  > Why do we need a mean of each variable as a plot

  > FRAMEWORK LogGDP should have units (even if we didn't in the artcile!)

  > So we see it in money

  > Drop the mean. We don't need it. FRAMEWORK Lock this format in. Always use units when available

  > The arrows should be longer, but with a max on them. So we can better see the direction.

  > Two thirds of length and it is perfect. Put this in FRAMEWORK

## 9. Simplified, tested the assumption I was unsure of, then fixed it

- **What I did:** Tested the prior, then fixed it.
- **Level:** Problem -> How the agent helps
- **Interaction:**
  > Did it replicate

  > Combine sub-questions 1 to 3 into a single section and simplify. Lets just keep it a simple case of fitting the model and looking at the dynamics

  > I still want to test if the uniform prior might make a difference

  The agent found that the evidence under a uniform prior depends on an arbitrary range. The income equation was the same at every range tried, but at the widest the democracy equation lost a term, which would have made zero democracy a resting state.

  > OK go back to Normal prior and FRAMEWORK use the normal prior throughout.

  > FRAMEWORK I want you to tidy through the instructions and take away anything too general. This is very specifically about dynamical systems fixed to social data

## 10. Asked a new research question: did the past predict the future?

- **What I did:** A new question: did 2006 predict the future?
- **Level:** The problem
- **Interaction:**
  > Did this democracy index stop in 2006?

  > I want to keep it that way.

  > OK. I wonder if we could add a second research question to this paper? Lets use a different democracy measure and see if the results up to 2006 replicate, but also lets look to see if the model up to 2006 truely predicts what happened the last 20 years?

  The picture held with V-Dem's index. The model fitted up to 2006 did worse than assuming every country changes by the average amount, and democracy fell in two thirds of the countries where it predicted a rise.

## 11. Brought in what the world knows about the period after 2006

- **What I did:** Two worlds, before and after 2006.
- **Level:** How you see the field
- **Interaction:**
  > One thing that is missing here is a stressing of a pre 2006 world and post 2006. The intro too is also about a pre-2000 world. We should add citations about how the world changed post-2012ish.

  > I am changing the framing of the paper. It is now more a look again at whether the description of increase in democracy we found in the original could predict the future. First we replicate the original study. Then we change data source (to collected data) and then we look at the future prediction based on what we knew from 2006 data

  > Before we read through, lets shorten by two thirds. Many of the results paragraphs contain lots of numbers and data that is unhelpful. Explain in words instead what the models say.

  > FRAMEWORK I don't wangt headers that refer to "Question 2" just write "Did the model predict the future?"

## 12. Judged which countries followed, using what I know about the countries

- **What I did:** Which countries followed the prediction.
- **Level:** The problem
- **Interaction:**
  > Could we make a list of countries that did roughly follow the predictions and those that didn't

  > India moved in the same direction in only a trivial sense. It vastly overshot the nullcline!

  > I think we need relative difference. For example Nigeria has a large change predicted and roughly follows it, while Italy had a small increase predicted and decreased. It feels wrong to say Italy followed model

  > I am intrested to see if maybe Africa did follow the model. Can you use the test to look at that hypothesis

  The criterion was fixed before computing. Africa followed the model no more often than the rest of the world (22% against 21%), and its year-by-year predictions were no better than the average-change model.

  > The report shouldn't mention it. We should have a discussion summarising these results and listing some countries which did continue as predicted and some that didn't from all over the world.

  > Much less and much more than predicted class is a bit confusing in the table for countries following or not following the model

## 13. Restated the brief: a fixed method, flexible questions

- **What I did:** Fixed method, flexible questions.
- **Level:** How you see the field -> How the agent helps
- **Interaction:**
  > FRAMEWORK We have moved a bit away from our original brief. The instudctions should ensure that this project is about fitting dynamical systems to socioeconomic variables. But the questions and discussion can vary a bit. In this case, we compared two types of democracy measure and we split at 2006 to see how the future played out. This is valid inside this project.

  > The writeup as it stands is good for now. This is what we should aim for in terms of non-technical langauge with full models in appendix. Write this in to your instructions

  > FRAMEWORK read through instrcutions now and really make sure we will be able to help people fit dynamical systems in the future. Also, replace Happiness report with this one as the sample.



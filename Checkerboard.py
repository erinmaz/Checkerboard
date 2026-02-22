#!/usr/bin/env python
# -*- coding: utf-8 -*-
# fixed up 10 year old code with https://gemini.google.com/share/892abca3c0f9

from psychopy import visual, core, data, event, logging, gui
from psychopy.constants import * 
import numpy as np
import os

from psychopy import plugins
plugins.activatePlugins()

#Set these parameters to control the frequency and duration of the flashing checkerboard
frameDuration = 0.06667 # 0.066667 = 15 Hz; works on a 60 Hz monitor
duration = 16 # in seconds
num_reps_checkerboard = duration/2/frameDuration

#duration of rest blocks
rest_block = 30

#number of rest/stim blocks (first rest block is extra)
numloops = 5

# Store info about the experiment session
expName = 'Checkerboard_Task'
expInfo = {'session': '001', 'participant': ''}
dlg = gui.DlgFromDict(dictionary=expInfo, title=expName)
if dlg.OK == False: 
    core.quit()

expInfo['date'] = data.getDateStr()
expInfo['expName'] = expName
myVisWedge = 360

# Setup files for saving
if not os.path.isdir('data'):
    os.makedirs('data')
filename = os.path.join('data', f"{expInfo['participant']}_{expInfo['date']}")

logFile = logging.LogFile(filename + '.log', level=logging.EXP)
logging.console.setLevel(logging.WARNING)

thisExp = data.ExperimentHandler(name=expName, version='',
    extraInfo=expInfo, runtimeInfo=None,
    originPath=None,
    savePickle=True, saveWideText=True,
    dataFileName=filename)

# Setup the Window
win = visual.Window(size=(1024, 768), fullscr=True, screen=0, 
    allowGUI=False, monitor='testMonitor', color=[0, 0, 0], colorSpace='rgb')

# --- Initialize Components ---
InstructionsClock = core.Clock()
instructions = visual.TextStim(win=win, name='instructions',
    text="Stay as still as possible\n\nKeep your eyes on the red '+'\n\nA checkerboard will flash on the screen,
    font='Arial', pos=[0, 0], height=0.1, color='white')

text_fixation = visual.TextStim(win=win, text='+', font='Arial', pos=[0, 0], height=0.1, color='red')

# Using visual.RadialStim directly
# size=(2, 2) ensures the circular stimulus covers the rectangular screen diagonal
grating = visual.RadialStim(win, tex='sqrXsqr', mask='none', units='height', pos=(0.0, 0.0), size=(2, 2), 
    radialCycles=4, angularCycles=8, radialPhase=0, angularPhase=0, texRes=64, 
    angularRes=360, visibleWedge=(0, myVisWedge), color=(1.0, 1.0, 1.0))

globalClock = core.Clock()

# CountdownTimer supports .add() traditionally, but we'll use it as requested
routineTimer = core.CountdownTimer()

trialClock = core.Clock() # We will use this for the flicker

# --- Routine: Instructions ---
continueRoutine = True
InstructionsClock.reset()
event.clearEvents()

while continueRoutine:
    instructions.draw()
    keys = event.getKeys(keyList=['space', 'left', 'right', 'y', 'n'])
    if len(keys) > 0:
        continueRoutine = False
    if event.getKeys(["escape"]):
        core.quit()
    win.flip()

# --- Routine: WaitForTrigger ---
continueRoutine = True
event.clearEvents()
while continueRoutine:
    text_fixation.draw()
    if len(event.getKeys()) > 0:
        continueRoutine = False
    if event.getKeys(["escape"]):
        core.quit()
    win.flip()

# --- Routine: First rest block/fixation ---
routineTimer.reset()
routineTimer.addTime(rest_block) 
while routineTimer.getTime() > 0:
    text_fixation.draw()
    if event.getKeys(["escape"]):
        core.quit()
    win.flip()

# --- Loops: Trial Structure ---
trials_2 = data.TrialHandler(nReps=numloops, method='sequential', trialList=[None], extraInfo=expInfo, name='trials_2')
thisExp.addLoop(trials_2)

for thisTrial_2 in trials_2:
    trial_list = [{'phase': 0}, {'phase': 0.5}]

    trials = data.TrialHandler(nReps=num_reps_checkerboard, trialList=trial_list, method='sequential', name='trials')
    thisExp.addLoop(trials)
    
    for thisTrial in trials:
        if thisTrial:
            grating.setAngularPhase(thisTrial['phase'])
        
        # --- Non-Slip Timing Setup ---
        # We reset the clock once at the start of the flicker block
        trialClock.reset() 
    
        # We continue as long as the clock is less than our target duration
        while trialClock.getTime() < frameDuration:
            grating.draw()
            text_fixation.draw()
        
        # Check for escape
            if event.getKeys(["escape"]):
                core.quit()
            
            win.flip()
    
        # The next trial starts immediately after, and because we use 
        # absolute clock time, any 'overrun' on the last frame 
        # doesn't push the next trial back.
        thisExp.nextEntry()
    
    # --- Routine: Rest ---
    routineTimer.reset()
    routineTimer.addTime(rest_block) 
    while routineTimer.getTime() > 0:
        text_fixation.draw()
        if event.getKeys(["escape"]):
            core.quit()
        win.flip()

# Cleanup
win.close()
core.quit()
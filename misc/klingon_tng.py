#!/usr/bin/env python

# "Klingon: The Next Generation"
# Version as of 2002-09-06.
# Based on the source code of "Klingon", by David A. Wheeler,
# Modified by James M. Jensen II <jmjensen002@hotmail.com>


# "Klingon" -- this is a Python version of an old tty game circa 1976 by
# David A. Wheeler (the original game was written in BASIC).
# (C) 2000-2002 David A. Wheeler <dwheeler@dwheeler.com> et al.

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.

# You should have received a copy of the GNU General Public License
# along with this program; if not, write to the Free Software
# Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111 USA


# A notice by David A. Wheeler that was in the original version:
# This code was more-or-less transliterated from the BASIC code, so don't
# look for great examples of Python programming style here.
# At the time, this was one of the very few games available on my school's
# PDP's, so it was a local "hit."  I'm happy to say that both the
# computers and games have gotten more sophisticated since then...!
# This program intentionally keeps the original user interface
# (numbered commands), "help" list, etc.


# Contributors:
# * 2002-09-6 James M. Jensen II
#       Revised code and added the "tachyon" commands.
# * 2002-09-4 David A. Wheeler
#       Minor bugfix; "global data" needed to be added to copmute_new_rank.
#

# Messages from James M. Jensen II:
# *  "Thank you" to David A. Wheeler for releasing this game
#    under the GPL.

import sys, string, whrandom, time
# import os

# Constants:
enterprise=0
klingon=1

class game_data:
    def __init__(self):
        # damage[0] = enterprise, [1] = klingon; larger is worse
        self.damage = [0, 0 ]
        self.distance = whrandom.random()*100 + 100
        self.rank=0

# Global values
data = game_data()
tachyon_stack = []
tachyon_data = None

def init_game():
    """init_game()  --  resets game data (except for rank)"""

    global data
    _rank = data.rank
    data = game_data()
    data.rank = _rank

    tachyon_stack = []

def show_instructions():
    """show_instructions()  --> Outputs a list of commands to the screen."""

    print
    print "Available Commands:"
    print "1 = Phaser           Range =   0 to 200"
    print "2 = Photon Torpedo   Range = 150 to 300"
    print "3 = Move Closer"
    print "4 = Move Away"
    print "5 = Self-Destruct"
    print "6 = Surrender"
    print "7 = Evasive Action"
    print "8 = Calculate Tachyon Waveform"
    print "9 = Emit Tachyon Burst"
    print

def get_command():
    """get_command()  -->  Takes user input, checks its validity,
    then returns it."""

    while 1:
        line = raw_input("Your Command? ")
        try:
            command = int(line)
        except ValueError:
            print "That was not a valid number.  Enter 0 for help."
            continue
        if command == 0:         show_instructions()
        elif 1 <= command <= 9: return command
        else: print "No such command; choose 0 for help."

def opponent(p):
    """opponent(p)  -->  returns the number that represents the opponent of
    player p."""

    return 1-p

def name(p):
    """name(p)  -->  returns the name of player p."""

    if p==0: return "U.S.S. Enterprise"
    else:    return "Klingon"

def dead(damage):
    """dead(damage)  -->  returns zero if dead, non-zero if alive
    (based on damage)."""

    if damage>12: return 1
    else:         return 0

def show_destruction(victim):
    """show_destruction(victim)  -->  return name of victim."""

    if victim==0:
        print "U.S.S. Enterprise destroyed!"
    else:
        print "K L I N G O N   D E S T R O Y E D"

def cause_damage(victim, shotvalue):
    """cause_damage(victim, shotvalue)  -->  Causes shotvalue units of 
damage
    to player victim."""

    d = data.damage[victim] + shotvalue
    if d > 12:
        show_destruction(victim)
        data.damage[victim] = d
        return
    if d >= 7 and data.damage[victim] < 7:  print "  Shields down."
    if d >= 11 and data.damage[victim] < 11:
        print "  Warp engines have suffered major damage."
    data.damage[victim] = d
    if d <= 3:   print "  Shields holding, no damage."
    elif d <= 5: print "  Shields weakening."
    elif d == 6: print "  Shields weakening... minor damage amidships."
    elif d == 7: pass   # print "Shields down."
    elif d == 8: print "  Minor damage to hull."
    elif d == 9: print "  Major damage to hull."
    elif d == 10: print "  Dilithium crystals overheating."
    elif d == 11: pass # print "Warp engines have suffered major damage."
    elif d == 12: print "  Photon torpedo tube destroyed!"

def game_over():
    """game_over()  -->  return zero if the game isn't over,
    non-zero if it is."""

    if dead(data.damage[enterprise]) or dead(data.damage[klingon]): return 1
    if data.distance > 300 or data.distance <= 0:    return 1
    return 0

def phaser(victim):
    """phaser(victim)  -->  Calculates the effects of a phaser attack
    on victim."""

    if data.distance > 200:
        print "Sorry, too far away for phasers."
        return
    if whrandom.random() > .7 - data.distance/1000:
        print "Miss."
        return
    if whrandom.random() < 0.05:
        print "Lucky shot!"
        shotvalue=3
    else:
        print "Phaser hits, damage done to " + name(victim) + ":"
        shotvalue=1
    cause_damage(victim, shotvalue)


def photon(victim):
    """photon(victim)  -->  Calculates the effects of a photon torpedo 
attack
    on victim."""

    if data.distance < 150:
        print "Sorry, too close for photon torpedos."
        return
    if whrandom.random() > .7 - data.distance/600:
        print "Miss."
        return
    if whrandom.random() < 0.05:
        print "Lucky shot!"
        shotvalue=4
    else:
        print "Photon Torpedo hits, damage done to " + name(victim) + ":"
        shotvalue=2
    cause_damage(victim, shotvalue)

def move(mover, direction):
    """move(mover, direction)  --  moves mover in direction"""

    if data.damage[mover] >= 11:
        data.distance = data.distance \
            + ( direction * (10 + 25*whrandom.random()) )
    else:
        data.distance = data.distance \
            + ( direction * (50 + 15*whrandom.random()) )
    if data.distance > 300:
        print "Out of range."
    if data.distance < 0:
        if whrandom.random() < 0.3:
            print "The ships have run past each other."
            data.distance = abs(data.distance) + 10
        else:
            print "The ships have crashed into each other!"
            data.damage[enterprise] = data.damage[klingon] = 100


def self_destruct(player):
    """self_destruct(player)  --  causes player to self-destruct."""

    print "  Auto-destruct sequence   A C T I V A T E D"

    # Used to use xrange() here instead of range;
    # I changed it because xrange is deprecated in the
    # latest version of Python.
    # -J. Jensen
    for x in range(5,0,-1):
        print x
        time.sleep(1)
    cause_damage(player, 100)
    # Make the range extremely variable, and create a small but nonzero
    # chance to hit faraway opponents:
    _range = whrandom.random()*90+10
    if whrandom.random() < 0.02: _range = _range * 5
    print "Radius of anti-matter explosion = %s" % _range
    if data.distance <= _range:
        cause_damage(opponent(player), 100)
    else:
        print name(opponent(player)) + " unharmed."

def surrender(player):
    """surrender(player)  --  call when player surrenders."""

    # In Star Trek, Klingons don't take prisoners, but consistency is
    # less important than gameplay...
    print "I accept your surrender."
    data.damage[player] = 100

def klingon_turn():
    """klingon_turn()  --  handles the Klingon's turn."""

    if data.damage[klingon] > 10 and data.damage[enterprise] < 8:
        # The situation is desparate!
        if data.distance <= 80:    command=5
        elif data.distance < 175: command=3
        else: command=4
    else:
        if whrandom.random() < 0.35:
            # Make a random choice.
            command=0
            while command==0:
                command=int(whrandom.random()*4 + 1)
                if   command==1 and data.distance>200:     command=2
                elif command==2 and data.distance<150:     command=1
                if command==2 and data.damage[klingon]>11: command=0
        else:  # Normal case, make a "reasonable decision"
            if   data.distance<80:  command=4
            elif data.distance<175: command=1
            elif data.distance<210: command=2
            else:                   command=3
    # Execute command selected.
    print "Klingon's turn:"
    if command == 1:
        print "  Klingon fires phasers."
        print " ",  # These keep things looking nice.
        phaser(0)
    elif command == 2:
        print "  Klingon fires photon torpedos."
        print " ",
        photon(0)
    elif command == 3:
        print "  Klingon moves closer."
        print " ",
        move(klingon, -1)
    elif command == 4:
        print "  Klingon moves away."
        print " ",
        move(klingon, 1)
    elif command == 5:
        print " Klingon initiates self-destruct!"
        print " ",
        self_destruct(1)
    else:
        print "  Klingon executes " + `command`


def compute_new_rank():
    """compute_new_rank()  --  adjusts the player's rank."""

    # Did we win (1), lose (-1), or draw (0)?
    win = 0
    if dead(data.damage[klingon]):    win = win + 1
    if dead(data.damage[enterprise]): win = win - 1
    data.rank = data.rank + win

def rank_name(rank):
    """rank_name  -->  returns the title associated with rank."""

    if   rank <= -3:  return "Son of a Romulan worm"
    elif rank == -2:  return "Latrine-cleaner"
    elif rank == -1:  return "Ensign"
    elif rank ==  0:  return "Lieutenant"
    elif rank ==  1:  return "Lieutenant Commander"
    elif rank ==  2:  return "Commander"
    elif rank ==  3:  return "Captain"
    elif rank ==  4:  return "Commodore"
    elif rank ==  5:  return "Admiral"
    elif rank ==  6:  return "Rear Admiral"
    elif rank ==  7:  return "Full Admiral"
    elif rank  > 100:  return "Honorary Q"
    elif rank  >  7:  return `(rank-3)` + "-star Full Admiral"

def display_rank():
    """display_rank  --  prints the player's rank to the screen."""

    print "Your current rank is: " + rank_name(data.rank) + "."


# Contributed functions:
def calculate_tachyon_waveform():
    """calculate_tachyon_waveform  --  stores data (or a random data)
    in tachyon_data"""

    global tachyon_data

    if whrandom.random() >= 0.15:
        tachyon_data = data
    else:
        tachyon_data = game_data()
        tachyon_data.damage = [ int( whrandom.random() * 10 ), \
                                int( whrandom.random() * 10 ) ]
        tachyon_data.rank = int( ( whrandom.random() * 7 ) - 3 )

    print "Tachyon waveform data calculated."

def emit_tachyon_burst():
    """emit_tachyon_burst  --  restores data from tachyon_data or
    tachyon_stack or (very rarely) random data"""

    n = whrandom.random()

    global data

    if n < 0.05 or tachyon_data == None:
        data = game_data()
        data.damage = [ int( whrandom.random() * 10 ), \
                        int( whrandom.random() * 10 ) ]
        data.rank = int( ( whrandom.random() * 7 ) - 3 )
    elif n < 0.1:
        for i in range( ( whrandom.random() * len(tachyon_stack) ) + 1 ):
            tmp_data = tachyon_stack.pop()
        data = tmp_data
    elif n < 0.15:
        # This is a  "do-it-again" effect, with "it"
        # being the last turn. I thought this effect was
        # cool, so I increased its probability.
        # - J. Jensen
        data = tachyon_stack.pop()
    else:
        data = tachyon_data

    print
    print "Tachyon burst emitted - time has shifted."

def push_tachyon_stack():
    """push_tachyon_stack  --  pushes data onto tachyon_stack"""

    if len(tachyon_stack) == 20:
        tachyon_stack.remove(tachyon_stack[0])
    tachyon_stack.append(data)


# Back to the functions included in the original code
def play_a_game():
    """play_a_game  --  plays the game"""

    init_game()
    print
    if data.rank < 5:
        print "Klingon coming in!"
    else:
        print "Klingon Flagship coming in!"
        data.damage[klingon] = -4
    print
    while 1:
        push_tachyon_stack()

        data.distance = data.distance + (whrandom.random() - 0.5)* 10
        if data.distance < 1:
            data.distance = 1 + (whrandom.random() * 2)
        print
        print "Distance to Klingon = " + `data.distance`
        print
        command = get_command()

        # some code for formatting output
        print
        print "Your turn:"
        print " ",

        if   command == 1: phaser(1)
        elif command == 2: photon(1)
        elif command == 3: move(0, -1)
        elif command == 4: move(0, 1)
        elif command == 5: self_destruct(0)
        elif command == 6: surrender(0)
        elif command == 8: calculate_tachyon_waveform()
        else: print

        if game_over(): break
        klingon_turn()
        if game_over(): break

        # Yes, there is a purpose to putting this here.
        elif command == 9: emit_tachyon_burst()


def main():
    """main()  --  the main function of the game"""

    print 'Welcome to "Klingon: The Next Generation" by James M. Jensen II.'
    print 'Klingon: TNG is based on the source for "Klingon", which was written'
    print 'by David A. Wheeler.'
    print
    print "The Original Notice:"
    print "Welcome to 'Klingon' by David A. Wheeler."
    print "(an exercise in retrocomputing; original game circa 1976)"
    print """\
You command the U.S.S. Enterprise and must defeat a Klingon Warbird."""
    print

    line = raw_input("Do you want instructions? ")
    if len(line) > 0 and string.upper(line[0]) == "Y":
        print
        show_instructions()

    print "When you want a list of choices, type 0 and press return."

    while 1:
        play_a_game()
        print; print
        compute_new_rank()
        display_rank()
        line = raw_input("Do you wish to play again? ")
        if len(line) > 0 and string.upper(line[0]) == "N":
            break


if __name__ == "__main__":
    # This kind of try...except block is very good for catching "Ctrl-C"
    # without spewing Python gibberesh.
    try:
        main()
    except KeyboardInterrupt:
        print
        print
        print "Program terminated by user."


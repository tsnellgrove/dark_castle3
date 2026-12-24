# program: Cleesh game engine
# name: Tom Snellgrove
# description: static dictionary initialization module


### this module declares static variables ###
### these variable values never change ###
### also, these variable values cannot be objects ###
### (because static_init => class_def) ###


### static dict ###
engine_static_dict = {

	### universal constants ###
    'engine_name' : "Cleesh",

	'engine_version' : '3.9.2 build 0016 [1/3/2026])', # api.features.bug-fix (internal); # Started Nov 23, 2025 - Completed Jan 3, 2026

	'debug_pwd' : 'xyzzy', # password to toggle debug mode; previously 'debug_poke53281,0'


	### Menu Constants ###
	'game_lst' : ['cup_of_tea', 'dark_castle'],


	### lists for input_cleanup, meta, and interp ###
	'articles_lst' : ['a', 'an', 'the'],

	'meta_one_cmd_lst' : [
			'quit', 'restart','score', 'version', 'credits', 'verbose', 'brief', 'superbrief', 
			'rand_mode', 'save', 'restore'
			], # meta commands have no method, do not interact w/ game; are handled in app_main.py

	'meta_two_cmd_lst' : ['debug', 'help', 'info'], # meta comamands that take an argument

	'meta_disp_lst' : [
			'quit', 'restart','score', 'version', 'credits', 'verbose', 'brief', 'superbrief', 
			'save', 'restore', 'help', 'debug'
			], # meta cmd display list; used for help

	'dir_lst' : [
			'north', 'south', 'east', 'west',  
            'northeast', 'northwest', 'southeast', 'southwest', 
			'up', 'down'
			], # cardinal directions

	'one_word_full_cmd_lst' : ['inventory', 'wait'], # full commands that are only ever one word

	'reserved_syntax_lst' : [
        	'verb_syn', 'hero_obj', 'hero_rm_obj', 'verb_str', 
            'do_noun_str', 'id_noun_str', 'prep_phrase_convert'
            ], # reserved syntax words that are not allowed in user input

	'action_verb_lst' : [
			'attack', 'climb', 'close', 'doff', 'drink', 'drop', 
			'eat', 'enter', 'examine', 'exit', 'give', 'go', 
			'jump', 'lock', 'move', 'open', 'push', 'pull', 'put', 'read', 
			'sit', 'show', 'stand', 'stow', 'take', 'unlock', 'wait', 'wear'
			], # action_verbs have a method and / or err routine

	'non_action_verb_lst' : [
			'get', 'inventory', 'look', 'swallow'
			], # non-action verbs are subsituted in syntax or asym_syn()

	'syn_verb_lst' : [
			'bite', 'carry', 'clobber', 'consume', 
			'depart', 'describe', 'devour', 'display', 'don', 'donate', 'feed', 'fight',
			'gobble', 'grab', 'hand', 'hide', 'hit', 'hold', 
			'ingest', 'insert', 'inspect', 'imbibe', 'jab', 'kill',
			'leap', 'list', 'munch', 'murder','offer', 
			'pack', 'peruse', 'place', 'present', 'press', 'proceed', 
			'quaff', 'release', 'remove', 'roll', 'run', 
			'scale', 'scan', 'search', 'shut', 'shove', 'sip', 'skim', 'slay', 'slide', 
			'stash', 'step', 'stuff', 'swig',
			'taste', 'tug', 'vault', 'walk', 'yank'
			], # symetric syn_verbs are substituted pre do_noun infer

	'debug_cmd_lst' : ['get_weight', 'capacity', 'where_is'], # full cmds only usable in debug mode

	'debug_disp_lst' : ['get_weight', 'capacity', 'where_is', 'rand_mode'], # used for help; 'rand_mode' = meta_cmd

	'prep_lst' : [
			'at', 'in', 'out', 'on', 'off', 'to', 'from', 'with','by','for','of','about','under','over',
			'between','behind','before','after','through','around','into', 'above', 'atop', 'down'
			], # available prepositions; not all are currently supported

	'verb_requires_prep_lst' : ['climb', 'go'], # infer / error if no prep given

	'intransitive_verb_lst' : 
    		['go', 'inventory', 'stand', 'jump', 'wait'
            ], # verbs which never reference a do_noun or id_noun

	'id_verb_w_do_meth_lst' : [
        	'unlock', 'lock', 'attack', 'drink'
            ], # verbs with id_nouns but who's verb method is linked to the do_noun

	'id_verb_w_id_meth_lst' : [
        	'put', 'show', 'give'
            ], # verbs with id_nouns but who's verb method is linked to the id_noun

	'verb_disp_lst' : [
			'attack', 'climb', 'drink', 'drop', 
			'eat', 'examine', 'give', 'go', 
			'open', 'push', 'pull', 'put', 'read', 
			'sit', 'show', 'take', 'unlock', 'wait', 'wear'
			], # used for help
    
	'var_outcome_verb_lst' : ['give', 'attack'], # for reference; not actually used in score.disp_score()

	'hand_mgmt_do_verb_lst' : ['wear', 'stow','drop', 'eat', 'put', 'show', 'give'], # verbs that require hand management for do_noun

	'hand_mgmt_id_verb_lst' : ['attack', 'lock', 'unlock', 'drink'], # verbs that require hand management for id_noun

	### input_cleanup dicts ###
	'abbreviations_dict' : {
		'n' : 'north',
		's' : 'south',
		'e' : 'east',
		'w' : 'west',
        'ne' : 'northeast',
		'nw' : 'northwest',
		'se' : 'southeast',
		'sw' : 'southwest',
		'u' : 'up',
		'd' : 'down',
		'i' : 'inventory',
		'l' : 'look',
		'x' : 'examine',
		'h' : 'help',
		'g' : 'again',
		'z' : 'wait',
        'q' : 'quit',
	},


	#### ONE WORD & ERRORS ####

	### one-word commands - non-objeects ###
	'credits' : "The Cleesh game engine was written and programmed by Tom.",

	### error messages ###
	'misc_err_0' : ", I have no idea what you're talking about!",
	'misc_err_1' : ", are you babbling again?",
	'misc_err_2' : ", I'm just going to pretend I didn't hear that.",
	'misc_err_3' : ", you've said some strange things over the years but that was a doosey!",
	'misc_err_4' : "! What would your Mother say if she heard you speaking like that!?",

	### direction errors ###
	'dir_err_0' : "Ouch! Stop walking into walls!",
	'dir_err_1' : "Ouch! You have walked into a wall.",
	'dir_err_2' : "There's no exit that way.",
	'dir_err_3' : "You can't go that way.",
	'dir_err_4' : "And exactly how do you propose to do that?",

	### common interpreter errors ###
    'unknown_verb_err_0' : "Please start your sentence with a known verb!",
    
	### help commands ###
	'help' : "Help syntax = 'help <option>'. Help options = 'basics', 'abbreviations', 'adjectives', 'articles', 'attack', 'creatures', 'command-queue', 'debug', 'inventory', 'meta-commands', 'multiples', 'prepositions', 'read', 'save', 'travel', 'verbosity', or 'verbs'.",
	'help_basics' : "You can 'take' an object that you can see. Use 'read' to read text you find written on objects. To travel, use the 'go' command: 'go <cardinal direction>'. Travel can be further abbreviated to just: '<cardinal direction>'.  You can view what you're carying using 'inventory'. Use 'look' to get a description of the room you're in. Start all multi-word commands with a verb. Type 'quit' to quit.",
	'help_creatures' : "Despite its age and state of disrepair, Dark Castle contains a number of creatures. Some are helpful, some are not. There are three main commands for interacting with creatures: 'show', 'give', and 'attack'. Showing an item to a creature may give you information about its opinion of that item. Giving an item to a creature may generate a useful response - particularly if it's an object that the creature has an opinion about. Alas, not all encounters can be resolved amicably - and for these cases there is the 'attack' command. Not surprisingly, this can generate a very hostile response (see 'help attack' for more info). Lastly, be aware that each creature has its own priorities and point of view and will respond to your actions accordingly.",
	'help_adjectives' : "Most nouns have an adjective (e.g. 'rusty key'). The interpreter recognizes adjectives but only requires them if other similar nouns are in the room. So 'take rusty key' and 'take key' are equivalent unless there is another key in the room.",
	'help_prepositions' : "There are several available prepositions including: 'in', 'on', 'with', 'to' and 'from'. 'in' and 'on' are used with the verb 'put'. This allows you to put items in containers or 'on' surfaces. Example: 'put the rusty key in the wooden chest' or 'put the cheese wedge on the shelf'. 'with' is used to indicate an object to use when performing an action. Example: 'unlock the crystal door with the platinum key'. If you use a verb that is typically performmed with an object (e.g. 'lock', 'unlock', or 'attack') - but omit the the 'with' clause - the Cleesh interpreter will assume that you want to perform the command with the object in your hand. 'to' is used with the verbs 'show' and 'give'. This allows you to specify which creature you want to show or give items to. Examples: 'show the rusty key to the goblin' or 'give the rusty key to the hedgehog'. 'from' is used with the verb 'drink'. Examples: 'drink water from cup'.",
    'help_read' :  "If you find an object with text written on it, you can 'read <text>'. Alternatively, 'examine <text>' and 'read <object with text on it>' produce similar results.",
	'help_attack' : "There are various creatures that reside in Dark Castle. Some are friendly but some may not be. You can 'attack' a creature using whatever weapon you are holding in your hand. If the creature is hostile and you are wielding the correct weapon you may be able to slay it. However there are risks to attacking as well. If the creature is friendly, an 'attack' may scare it away and you may lose a valuble ally. And if the creature is hostile but you are wielding the wrong weapon, you yourself may perish. As in real life, combat in Dark Castle is frought!",
	'help_debug_error' : "The first rule of debug mode is that we don't talk about debug mode.",
	'help_debug' : "There are currently 3 main features to debug mode: 1) Python errors are shown rather than muted, 2) A module prefix is provided for game errors, and 3) The following debug verbs are usable: ",
    'help_save' : "Type 'save' to save your game. Type 'restore' to restore from save. There is only one save slot. New saves over-write old saves. Restoring over-writes current game state.",
    'help_travel' : "You can 'go' in the following cardinal directions: ",
    'help_multiples' : "The 'take' or 'drop' commands can be used with multiple items by specifying 'all'. For example: 'take all' or 'drop all'. You can also exclude one item by using the 'except' clause. For example: 'take all except rusty key'.",
    'help_command-queue' : "In cases where you already know your next several commands, you can enter them on one line, separated by commas. For example: 'go north, open door, take sword'. The game will process each command in order.",
    'help_inventory' : "Your inventory includes what is in your hand, what you are wearing, and what is in your backpack. Other creatures can see what is in your hand and what your are wearing but not what is in your backpack. If you issue a command that requires an item to be in your hand (e.g. 'drop sock') but the item is currently worn or in your backpack, the Cleesh interpreter will implicitly move the item to your hand and any item already in your hand will be simultaneously moved to your backpack.",
    'help_verbosity' : "There are three verbosity modes: 'verbose', 'brief', and 'superbrief'. In 'verbose' mode, you receive full descriptions of rooms and objects each time you enter a room. In 'brief' mode, you receive full descriptions only the first time you enter a room. In 'superbrief' mode, you never receive full descriptions of rooms unless you explicitly issue a 'look' command. You can switch verbosity modes at any time by typing 'verbose', 'brief', or 'superbrief'. The default mode at the start of the game is 'verbose'.",
}


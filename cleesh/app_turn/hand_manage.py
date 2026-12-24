# program: cleesh
# author: Tom Snellgrove
# module description: performs hand management functions prior to execution functions


### import statements ###


### main routines ###

def hand_mgmt(word_lst, gs):
    verb_str = word_lst[0]
    is_swappable = False

    if verb_str in gs.io.get_lst('hand_mgmt_do_verb_lst','eng'):
        uni_noun_obj = word_lst[1] # do_noun_obj
        is_swappable = True
    elif verb_str in gs.io.get_lst('hand_mgmt_id_verb_lst','eng'):
        uni_noun_obj = word_lst[3] # id_noun_obj
        is_swappable = True

    if is_swappable and not gs.core.hero.chk_in_hand(uni_noun_obj):
        if gs.core.hero.chk_in_bkpk(uni_noun_obj) and verb_str not in ['stow']:
            gs.core.hero.put_in_hand(uni_noun_obj, gs)
            gs.core.hero.bkpk_lst_remove(uni_noun_obj)
        elif gs.core.hero.chk_is_worn(uni_noun_obj) and verb_str not in ['wear']:
            gs.core.hero.put_in_hand(uni_noun_obj, gs)
            gs.core.hero.worn_lst_remove(uni_noun_obj)
            gs.io.buffer(f"(Removing the {uni_noun_obj.full_name} first)")
            gs.io.buff_s(f"{gs.core.hero.name}_remove_{uni_noun_obj.descript_key}")

    return

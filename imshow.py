import cv2
pic_tableList=cv2.imread('./doc/renoOrgin/table_list_new_orginal.jpg')
pic_bet_begain=cv2.imread('./doc/renoOrgin/betbegin_13s_orginal.jpg')
#cv2.imshow('bet_begain',pic_bet_begain)
template_bet_begain=pic_bet_begain[1150:1240,450:650]


pic_opt_page=cv2.imread('./doc/renoOrgin/save_opt_orginal.jpg')
pic_game_mode=cv2.imread('./doc/renoOrgin/gamemode_orginal.jpg')
pic_win_page=cv2.imread('./doc/renoOrgin/win_ogrinal.jpg')
pic_loss_page=cv2.imread('./doc/renoOrgin/loss_orginal.jpg')
pic_fair_page=cv2.imread('./doc/renoOrgin/gamemode_orginal.jpg')
pic_software_page=cv2.imread('./doc/renoOrgin/softupdate_orginal.jpg')
pic_washCard_page=cv2.imread('./doc/renoOrgin/washcard_ogrinal.jpg')
pic_home_page=cv2.imread('./doc/renoOrgin/home_orginal.jpg')
template_home=pic_home_page[1600:1850,80:250]
tempfile_software=pic_software_page[800:900,80:450]
template_washCard=pic_washCard_page[980:1080,450:640]
tempfile_win=pic_win_page[950:1150,450:630]
tempfile_loss=pic_loss_page[1080:1220,450:630]
tempfile_fair=pic_fair_page[1510:1600,490:600]
template_table_list=pic_tableList[700:780,40:240]

template_opt_page=pic_opt_page[850:1000,500:900]
template_game_mode=pic_game_mode[470:750,60:360]
cv2.imshow('wash',template_washCard)
cv2.imshow('soft',tempfile_software)
cv2.imshow('fir',tempfile_fair)
cv2.imshow('win',tempfile_win)
cv2.imshow('loss',tempfile_loss)

cv2.imshow('tablelist',template_table_list)
cv2.imshow('gameMode',template_game_mode)
cv2.imshow('opt',template_opt_page)
cv2.imshow('home',template_home)
cv2.imwrite('./doc/pic_template/reno_home_template.jpg',template_home)
cv2.imwrite('./doc/pic_template/reno_table_list_template.jpg',template_table_list)
cv2.imwrite('./doc/pic_template/reno_game_mode_template.jpg',template_game_mode)
#cv2.imwrite('./doc/pic_template/reno_begin_template.jpg',template_bet_begain)
cv2.imwrite('./doc/pic_template/reno_opt_template.jpg',template_opt_page)
cv2.imwrite('./doc/pic_template/reno_win_page.png',tempfile_win)
cv2.imwrite('./doc/pic_template/reno_loss_page.png',tempfile_loss)
cv2.imwrite('./doc/pic_template/reno_fair_page.png',tempfile_fair)
cv2.imwrite('./doc/pic_template/reno_software.png',tempfile_software)
#cv2.imwrite('./doc/pic_template/reno_washCard.png',template_washCard)

cv2.waitKey()
jmp start

var pos0 0
var pos1 0

label start

varloc ascii
sta pos0
stb pos1

label loop
	lda pos0
	ldb pos1
	setadr
	ldadra
	int 0

	lda pos1
	ldib 1
	add
	sta pos1

	lda pos0
	ldib 0
	add
	sta pos0
	clrcf

	jmp loop

label ascii
var data 72
var data 101
var data 108
var data 108
var data 111
var data 114
var data 108
var data 100
var data 33

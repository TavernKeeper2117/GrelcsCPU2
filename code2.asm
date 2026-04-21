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
	jmpaz end ; end if at the end :)
	int 0
	;int 2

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
	
label end
	jmp end

label ascii
var data 72 ; H
var data 101 ; e
var data 108 ; l
var data 108 ; l
var data 111 ; o
var data 114 ; r
var data 108 ; l
var data 100 ; d
var data 33 ; !

var data 0 ; end of ascii data

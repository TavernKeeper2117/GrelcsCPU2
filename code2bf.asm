jmp start

var > 62   ; bf ascii
var < 60
var + 43
var - 45
var . 46
var , 44
var [ 91
var ] 93
var zero 0

var pointer0 0
var pointer1 0

var pos0 0
var pos1 0

var inst 0

var g 0

label start ; program start
	
	varloc array ; put the array pointer into pointer0 and pointer1
	sta pointer0
	stb pointer1
	
	varloc program ; put the program pointer into pos0 and pos1
	sta pos0
	stb pos1

label loop
	
	lda pos0 ; get the program pointer and put it into addr
	ldb pos1
	setadr
	
	;int 0
	;swap
	;int 0
	
	ldadra ; get the program at the pointer
	
	sta inst
	;int 0
	
	lda inst
	ldb > ; test for >
	cmp
	jmpanz do>
	
	lda inst
	ldb < ; test for <
	cmp
	jmpanz do<
	
	lda inst
	ldb + ; test for +
	cmp
	jmpanz do+
	
	lda inst
	ldb - ; test for -
	cmp
	jmpanz do-
	
	lda inst
	ldb . ; test for .
	cmp
	jmpanz do.
	
	lda inst
	ldb , ; test for ,
	cmp
	jmpanz do,
	
	lda inst
	ldb [ ; test for [
	cmp
	jmpanz do[
	
	lda inst
	ldb ] ; test for [
	cmp
	jmpanz do]
	
	lda inst
	ldb zero ; test for [
	cmp
	jmpanz end

label loopend
	
	;clrcf ; clear the carry flag :)
	
	;lda pos1
	;ldib 1 ; add 1
	;add
	
	;sta pos1 ; save the value :)
	
	;lda pos0
	;ldib 0 ; do it again for the other byte
	;add
	
	;sta pos0 ; save the value :)
	
	gosub incpos
	
	clrcf
	
	jmp loop

label do>
	lda pointer1
	ldib 1 ; add 1
	add
	sta pointer1 ; save the value :)
	
	lda pointer0
	ldib 0 ; do it again for the other byte
	add
	sta pointer0 ; save the value :)
	
	jmp loopend

label do<
	lda pointer1
	ldib 1 ; subtract 1
	sub
	sta pointer1 ; save the value :)
	
	lda pointer0
	ldib 0 ; do it again for the other byte
	sub
	sta pointer0 ; save the value :)
	
	jmp loopend

label do+
	lda pointer0 ; get the pointer and put it into addr
	ldb pointer1
	setadr
	
	ldadra ; get the contents from the pointer
	
	ldib 1 ; add 1
	add
	stadra ; save the value :)
	
	jmp loopend

label do-
	lda pointer0 ; get the pointer and put it into addr
	ldb pointer1
	setadr
	
	ldadra ; get the contents from the pointer
	
	ldib 1 ; subtract 1
	sub
	stadra ; save the value :)
	
	jmp loopend
	



label do.
	;ldia 33
	;int 0
	lda pointer0 ; get the pointer and put it into addr
	ldb pointer1
	setadr
	
	ldadra ; get the contents from the pointer
	
	int 0 ; print the pointer
	
	jmp loopend

label do,
	lda pointer0 ; get the pointer and put it into addr
	ldb pointer1
	setadr

	ldadra ; get the contents from the pointer

	int 1 ; get input

	stadra ; save the value :)

	jmp loopend
	
label do[
	lda pointer0 ; get the pointer and put it into addr
	ldb pointer1
	setadr
	
	ldadra ; get the contents from the pointer
	
	jmpanz loopend
	
	ldia 1
	sta g
	
	label [loop
		gosub incpos
		
		lda pos0 ; get the program pointer and put it into addr
		ldb pos1
		setadr
		ldadra ; get the program at the pointer
		sta inst
		
		;lda inst
		ldb [
		cmp
		jmpaz e[
		
		lda g
		inca
		sta g
		
	label e[
		lda inst
		ldb ]
		cmp
		jmpaz f[
		
		lda g
		ldib 1
		sub
		sta g
	label f[
		lda g ; check if [] is skipped
		jmpanz [loop
		
	gosub decpos
	jmp loopend

label do]
	lda pointer0 ; get the pointer and put it into addr
	ldb pointer1
	setadr
	
	ldadra ; get the contents from the pointer
	
	jmpaz loopend
	
	ldia 1
	sta g
	
	label ]loop
		gosub decpos
		lda pos0 ; get the program pointer and put it into addr
		ldb pos1
		setadr
		ldadra ; get the program at the pointer
		sta inst
		
		;lda inst
		ldb ]
		cmp
		jmpaz e]
		
		lda g
		inca
		sta g
		
	label e]
		lda inst
		ldb [
		cmp
		jmpaz f]
		
		lda g
		ldib 1
		sub
		sta g
	label f]
		lda g ; check if [] is skipped
		jmpanz ]loop
		
	;gosub decpos
	gosub decpos
	jmp loopend

label incpos
	clrcf ; clear the carry flag :)
	
	lda pos1
	ldib 1 ; add 1
	add
	
	sta pos1 ; save the value :)
	
	lda pos0
	ldib 0 ; do it again for the other byte
	add
	
	sta pos0 ; save the value :)
	
	clrcf
	
	return

label decpos
	clrcf ; clear the carry flag :)
	
	lda pos1
	ldib 1 ; subtract 1
	sub
	
	sta pos1 ; save the value :)
	
	lda pos0
	ldib 0 ; do it again for the other byte
	sub
	
	sta pos0 ; save the value :)
	
	clrcf
	
	return

label program ; program data

var data 43
var data 91
var data 45
var data 45
var data 62
var data 45
var data 91
var data 62
var data 62
var data 43
var data 62
var data 45
var data 45
var data 45
var data 45
var data 45
var data 60
var data 60
var data 93
var data 60
var data 45
var data 45
var data 60
var data 45
var data 45
var data 45
var data 93
var data 62
var data 45
var data 46
var data 62
var data 62
var data 62
var data 43
var data 46
var data 62
var data 62
var data 46
var data 46
var data 43
var data 43
var data 43
var data 91
var data 46
var data 62
var data 93
var data 60
var data 60
var data 60
var data 60
var data 46
var data 43
var data 43
var data 43
var data 46
var data 45
var data 45
var data 45
var data 45
var data 45
var data 45
var data 46
var data 60
var data 60
var data 45
var data 46
var data 62
var data 62
var data 62
var data 62
var data 43
var data 46


var data 0 ; end of program

array 128
label array
array 128

label end
	jmp end

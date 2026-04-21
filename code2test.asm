jmp start

var d 255

label start
lda d
ldib 255
add
sta d
int 2
ldia 0
ldib 0
add
int 0

ldia 37
ldib 3
cmp
int 2

jnz r
jmp end

label r
ldia 33
int 0

label end
jmp end

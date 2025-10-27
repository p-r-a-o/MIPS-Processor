.data
a: .word 1 2 3 1 2 3      # Array of integers
n: .word 6               # Size of the array
resultMsg: .asciiz "Sum: "
    .text
    .globl main


main:
    la $t0,a # pointer to start of array
    lw $t1,n # initialize size of array
    li $t2, 0 #index i;
    li $t3, 0 #index j;
i_loop:
    li $t3 0
j_loop:
    mul $t5 $t3 4
    add $t5 $t5 $t0
    lw $s0 0($t5)
    addi $t6 $t5 4
    lw $s1 0($t6)
    ble $s0 $s1 not_if
    sw $s1 0($t5)
    sw $s0 0($t6)
not_if:
    addi $t3 $t3 1
    subi $t8 $t1 1
    blt $t3 $t8 j_loop
end_w:   
    addi $t2 $t2 1
    blt $t2 $t1 i_loop



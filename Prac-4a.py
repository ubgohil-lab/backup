#include <stdio.h>
#define MAX 50

char stack[MAX];
int top = -1;

/* Push operation */
void push(char ch) {
    if (top == MAX - 1) {
        printf("Stack Overflow\n");
    } else {
        stack[++top] = ch;
    }
}

/* Pop operation */
char pop() {
    if (top == -1) {
        printf("Stack Underflow\n");
        return '\0';
    } else {
        return stack[top--];
    }
}

int main() {
    char str[50];
    int i;

    printf("Enter a string: ");
    gets(str);

    /* Push each character */
    for (i = 0; str[i] != '\0'; i++) {
        push(str[i]);
    }

    printf("Popped characters (Reverse string): ");
    while (top != -1) {
        printf("%c", pop());
    }

    return 0;
}

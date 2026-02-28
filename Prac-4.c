#include <stdio.h>

#define MAX 5

char stack[MAX];
int top = -1;

/* Push */
void push(char ch) {
    stack[++top] = ch;
}

/* Pop */
void pop() {
    top--;
}

int main() {
    char exp[5];
    int i, valid = 1;

    printf("Enter expression: ");
    gets(exp);

    for (i = 0; exp[i] != '\0'; i++) {
        if (exp[i] == '(') {
            push('(');
        } else if (exp[i] == ')') {
            if (top == -1) {
                valid = 0;
                break;
            } else {
                pop();
            }
        }
    }

    if (top != -1)
        valid = 0;

    if (valid)
        printf("Balanced Parentheses\n");
    else
        printf("Not Balanced Parentheses\n");

    return 0;
}

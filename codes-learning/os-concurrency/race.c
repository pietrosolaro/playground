#include <stdio.h>
#include <pthread.h>

long counter = 0;                 // shared data

void *work(void *arg) {
    for (int i = 0; i < 1000000; i++)
        counter++;                // critical section, not protected
    return NULL;
}

int main(void) {
    pthread_t a, b;
    pthread_create(&a, NULL, work, NULL);
    pthread_create(&b, NULL, work, NULL);
    pthread_join(a, NULL);
    pthread_join(b, NULL);
    printf("counter = %ld (expected 2000000)\n", counter);
    return 0;
}

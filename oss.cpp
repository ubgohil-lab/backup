#include <stdio.h>
#include <unistd.h> 

/* ===== Task States ===== */
enum State {
    READY,
    RUNNING,
    BLOCKED
};

/* ===== Task Control Block ===== */
struct Task {
    int id;
    State state;
    void (*taskFunc)();
};

/* ===== Simple Spinlock Mutex ===== */
class Mutex {
    volatile int locked;
public:
    Mutex() : locked(0) {}

    void lock() {
        while (locked);
        locked = 1;
    }

    void unlock() {
        locked = 0;
    }
};

Mutex resourceLock;

/* ===== Real-Time Tasks ===== */
void sensorTask() {
    resourceLock.lock();
    printf("[Sensor] Reading temperature\n");
    resourceLock.unlock();
}

void controlTask() {
    resourceLock.lock();
    printf("[Control] Adjusting fan speed\n");
    resourceLock.unlock();
}

void displayTask() {
    resourceLock.lock();
    printf("[Display] Showing data\n");
    resourceLock.unlock();
}

/* ===== RTOS Scheduler ===== */
class Scheduler {
    Task tasks[3];
    int currentTask;

public:
    Scheduler() : currentTask(0) {
        tasks[0] = {1, READY, sensorTask};
        tasks[1] = {2, READY, controlTask};
        tasks[2] = {3, READY, displayTask};
    }

    void schedule() {
        for (int i = 0; i < 3; i++) {
            if (tasks[i].state == READY) {
                tasks[i].state = RUNNING;
                tasks[i].taskFunc();
                tasks[i].state = READY;
            }
        }
    }
};

/* ===== Kernel Main Loop ===== */
int main() {
    Scheduler kernel;

    while (1) {   // Kernel never exits
        kernel.schedule();
        sleep(10);
    }

    return 0;
}

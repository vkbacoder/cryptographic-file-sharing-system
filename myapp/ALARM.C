#include <stdio.h>
#include <time.h>
#include <unistd.h> // for sleep()
#include <string.h>
#include <stdlib.h>

void moveTextDisplay() {
    char text[] = ">>> GOOD MORNING! TIME TO MOVE <<<";
    int len = strlen(text);
    int i;

    for (i = 0; i < 40; i++) {
        system("clear");
        for (int j = 0; j < i; j++)
            printf(" ");
        printf("%s\n", text);
        usleep(100000); // 0.1 second
    }
}

int main() {
    int alarmHour = 7;     // Change this to your preferred hour
    int alarmMinute = 0;   // Change this to your preferred minute

    while (1) {
        time_t now = time(NULL);
        struct tm *t = localtime(&now);

        if (t->tm_hour == alarmHour && t->tm_min == alarmMinute) {
            printf("\n*** WAKE UP! IT'S %02d:%02d AM ***\n", alarmHour, alarmMinute);
            moveTextDisplay();
            break;
        }

        sleep(60); // Check every minute
    }

    return 0;
}
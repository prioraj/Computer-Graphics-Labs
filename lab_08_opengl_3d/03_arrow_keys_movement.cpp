#include <GL/glut.h>
#include <stdlib.h>

float xPos = 0.0f, yPos = 0.0f, zPos = -5.0f;
float angle = 0.0f;
float scale = 1.0f;

void display() {
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT);
    glLoadIdentity();
    glTranslatef(xPos, yPos, zPos);
    glRotatef(angle, 0.0f, 1.0f, 0.0f);
    glScalef(scale, scale, scale);
    glColor3f(0.2f, 0.8f, 0.4f);
    glutSolidCube(1.5);
    glutSwapBuffers();
}

void keyboard(unsigned char key, int x, int y) {
    switch (key) {
        case 'r': zPos += 0.1f; break;
        case 'f': zPos -= 0.1f; break;
        case 'q': angle += 5.0f; break;
        case 'e': angle -= 5.0f; break;
        case '+': scale += 0.1f; break;
        case '-': scale -= 0.1f; break;
        case 27: exit(0);
    }
    glutPostRedisplay();
}

void specialKeys(int key, int x, int y) {
    if (key == GLUT_KEY_UP) yPos += 0.1f;
    if (key == GLUT_KEY_DOWN) yPos -= 0.1f;
    if (key == GLUT_KEY_LEFT) xPos -= 0.1f;
    if (key == GLUT_KEY_RIGHT) xPos += 0.1f;
    glutPostRedisplay();
}

void reshape(int w, int h) {
    if (h == 0) h = 1;
    glViewport(0, 0, w, h);
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    gluPerspective(45.0, (double)w / h, 1.0, 100.0);
    glMatrixMode(GL_MODELVIEW);
}

void init() {
    glEnable(GL_DEPTH_TEST);
    glClearColor(0.0f, 0.0f, 0.0f, 1.0f);
}

int main(int argc, char** argv) {
    glutInit(&argc, argv);
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH);
    glutInitWindowSize(700, 600);
    glutCreateWindow("Arrow Key Control");
    init();
    glutDisplayFunc(display);
    glutReshapeFunc(reshape);
    glutKeyboardFunc(keyboard);
    glutSpecialFunc(specialKeys);
    glutMainLoop();
    return 0;
}

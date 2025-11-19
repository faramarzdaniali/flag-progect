from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math, time

width, height = 1000, 600
t = 0

segments = 80
flag_length = 1.4
flag_height = 0.7

def draw_gradient_sky():
    glBegin(GL_QUADS)
    glColor3f(0.3, 0.5, 1.0)
    glVertex2f(-1, 1)
    glVertex2f(1, 1)

    glColor3f(0.7, 0.9, 1.0)
    glVertex2f(1, -0.1)
    glVertex2f(-1, -0.1)
    glEnd()

def draw_mountains():
    glBegin(GL_TRIANGLE_STRIP)
    for x in range(-100, 101):
        fx = x / 100
        height_m = 0.2 * math.sin(3*fx) + 0.3 * math.sin(7*fx) + 0.1
        glColor3f(0.25, 0.25, 0.25)
        glVertex2f(fx, height_m)
        glColor3f(0.15, 0.15, 0.15)
        glVertex2f(fx, -1)
    glEnd()

def draw_pole():
    glBegin(GL_QUADS)
    glColor3f(0.75, 0.75, 0.75)
    glVertex2f(-0.75, -1)
    glVertex2f(-0.72, -1)
    glVertex2f(-0.72, 1)
    glVertex2f(-0.75, 1)
    glEnd()

def draw_flag():
    global t

    glBegin(GL_QUADS)

    for i in range(segments):
        x1 = -0.72 + (flag_length / segments) * i
        x2 = -0.72 + (flag_length / segments) * (i + 1)

        # موج طبیعی‌تر
        offset1 = 0.06 * math.sin(6 * x1 + t) + 0.03 * math.sin(2 * x1 + 0.5 * t)
        offset2 = 0.06 * math.sin(6 * x2 + t) + 0.03 * math.sin(2 * x2 + 0.5 * t)

        # بالای پرچم سایه روشن می‌گیرد
        shade1 = 0.06 * math.sin(6 * x1 + t)
        shade2 = 0.06 * math.sin(6 * x2 + t)

        # نوار سبز
        glColor3f(0.0 + shade1, 0.6 + shade1, 0.0)
        glVertex2f(x1, 0.3 + offset1)
        glColor3f(0.0 + shade2, 0.6 + shade2, 0.0)
        glVertex2f(x2, 0.3 + offset2)

        glVertex2f(x2, 0.7 + offset2)
        glVertex2f(x1, 0.7 + offset1)

        # نوار سفید (با سایه بسیار ملایم)
        glColor3f(1.0 - 0.1*shade1, 1.0 - 0.1*shade1, 1.0 - 0.1*shade1)
        glVertex2f(x1, -0.1 + offset1)
        glColor3f(1.0 - 0.1*shade2, 1.0 - 0.1*shade2, 1.0 - 0.1*shade2)
        glVertex2f(x2, -0.1 + offset2)

        glVertex2f(x2, 0.3 + offset2)
        glVertex2f(x1, 0.3 + offset1)

        # نوار قرمز
        glColor3f(0.8 + shade1, 0.0, 0.0)
        glVertex2f(x1, -0.5 + offset1)
        glColor3f(0.8 + shade2, 0.0, 0.0)
        glVertex2f(x2, -0.5 + offset2)

        glVertex2f(x2, -0.1 + offset2)
        glVertex2f(x1, -0.1 + offset1)

    glEnd()


def render():
    glClear(GL_COLOR_BUFFER_BIT)

    draw_gradient_sky()
    draw_mountains()
    draw_pole()
    draw_flag()

    glutSwapBuffers()


def update(v):
    global t
    t += 0.05
    glutPostRedisplay()
    glutTimerFunc(16, update, 0)


def init():
    glClearColor(0.2, 0.2, 0.3, 1)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-1, 1, -1, 1)


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(width, height)
    glutCreateWindow(b"Beautiful Waving Flag - Scenic Edition")
    init()

    glutDisplayFunc(render)
    glutTimerFunc(16, update, 0)
    glutMainLoop()


if __name__ == "__main__":
    main()

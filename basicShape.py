import sys
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

def display():

    glClear(GL_COLOR_BUFFER_BIT)
    # glColor3f(1.0,1.0,1.0)

    glBegin(GL_QUADS)
    glColor3f(0.5, 0.7, 0.3)

    glVertex3f(0.05, 0.05, 0.0)
    glVertex3f(0.35, 0.05, 0.0)
    glVertex3f(0.40, 0.35, 0.0)
    glVertex3f(0.00, 0.35, 0.0)


    glEnd()

    glBegin(GL_TRIANGLES)

    glColor3f(1.0,1.0, 0.0)
    glVertex3f(0.5, 0.05, 0.0)
    glVertex3f(0.75, 0.05, 0.0)
    glVertex3f(0.5, 0.35, 0.0)


    glColor3f(1.0, 0.0, 1.0)
    glVertex3f(0.5, 0.35, 0.0)
    glVertex3f(0.75, 0.05, 0.0)
    glVertex3f(0.75, 0.35, 0.0)

    glColor3f(0.0, 1.0, 1.0)
    glVertex3f(0.5, 0.35, 0.0)
    glVertex3f(0.75, 0.35, 0.0)
    glVertex3f(0.63, 0.50, 0.0)

    glColor3f(1.0, 1.0, 1.0)
    glVertex3f(0.30, 0.65, 0.0)
    glVertex3f(0.60, 0.65, 0.0)
    glVertex3f(0.45, 0.85, 0.0)
    




    glEnd()

    glFlush()







def init():
    glClearColor(0.0, 0.0, 0.0, 0.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    
    glOrtho(0.0, 1.0, 0.0, 1.0, -10.0, 10.0)

     


def main():

    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600,600)
    glutInitWindowPosition(100,100)
    glutCreateWindow(b"Basic Shape")
    
    init()
    glutDisplayFunc(display)
    glutMainLoop()


if __name__ =="__main__":
    main()

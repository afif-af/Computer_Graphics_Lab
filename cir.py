from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1.0,1.0, 0.0)
    glPointSize(2.0)
    glBegin(GL_POINTS)

    x=0
    y=r
    p=1-r

    while(x<=y):
        if p<0:
            x=x+1
            p=p +(2*x) +1

        else:
            x=x+1
            y=y-1
            p=p+(2*x) + 1 -(2*y)

        print(x, y)

        glVertex3f(x/100, y/100, 0.0)
        glVertex3f(y/100, x/100, 0.0)
        glVertex3f(-x/100, y/100, 0.0)
        glVertex3f(-y/100, x/100, 0.0)
        glVertex3f(x/100, -y/100, 0.0)
        glVertex3f(y/100, -x/100, 0.0)
        glVertex3f(-x/100, -y/100, 0.0)
        glVertex3f(-y/100, -x/100, 0.0)







    glEnd()
    glFlush()


def init():
    glClearColor(0.0,0.0,0.0,0.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    glOrtho(-1.0, 1.0, -1.0,1.0,-1.0,1.0)



def main():
    global x,y,p, r
    r =int(input("Enter radius: "))


    
    
    
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE |GLUT_RGB)
    glutInitWindowSize(500,500)
    glutInitWindowPosition(100,100)
    glutCreateWindow(b"Circle drawing")

    init()
    glutDisplayFunc(display)
    glutMainLoop()


if __name__ =="__main__":
    main()

    

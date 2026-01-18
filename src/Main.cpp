#include <QApplication>

#include <QtPlugin>

Q_IMPORT_PLUGIN(QXcbIntegrationPlugin)

#include "MainWindow.hpp"

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);

    MainWindow window;
    window.show();

    return app.exec();
}

#pragma once

#include <memory>

#include <QMainWindow>
#include <ui_MainWindow.h>

namespace Ui {

class MainWindow;

}  // namespace Ui

class MainWindow : public QMainWindow {
    Q_OBJECT

public:
    explicit MainWindow(QWidget *parent = nullptr);

private:
    std::unique_ptr<Ui::MainWindow> ui;
};

from PyQt6.QtCore import Qt, QRect, QSize
from PyQt6.QtWidgets import QLayout,QLayoutItem,QSizePolicy,QToolButton,QLineEdit,QWidget


class FlowLayout(QLayout):

    def __init__(self, parent=None, margin=0, spacing=5):
        super().__init__(parent)

        self.setContentsMargins(margin, margin, margin, margin)
        self.setSpacing(spacing)

        self.items = []

    def addItem(self, item: QLayoutItem):
        self.items.append(item)

    def count(self):
        return len(self.items)

    def itemAt(self, index):
        if 0 <= index < len(self.items):
            return self.items[index]
        return None

    def takeAt(self, index):
        if 0 <= index < len(self.items):
            return self.items.pop(index)
        return None

    def expandingDirections(self):
        return Qt.Orientation(0)

    def hasHeightForWidth(self):
        return True

    def heightForWidth(self, width):
        return self._doLayout(QRect(0, 0, width, 0), True)

    def setGeometry(self, rect):
        super().setGeometry(rect)
        self._doLayout(rect, False)

    def sizeHint(self):
        return self.minimumSize()

    def minimumSize(self):
        size = QSize()

        for item in self.items:
            size = size.expandedTo(item.minimumSize())

        margins = self.contentsMargins()

        size += QSize(
            margins.left() + margins.right(),
            margins.top() + margins.bottom()
        )

        return size

    def _doLayout(self, rect, test_only):
        margins = self.contentsMargins()

        effective_rect = rect.adjusted(
            margins.left(),
            margins.top(),
            -margins.right(),
            -margins.bottom()
        )

        x = effective_rect.x()
        y = effective_rect.y()

        line_height = 0
        spacing = self.spacing()

        for item in self.items:
            widget = item.widget()

            if widget is None:
                continue

            space_x = spacing
            space_y = spacing

            item_size = item.sizeHint()

            next_x = x + item_size.width()

            # Precisa quebrar a linha?
            if (
                next_x > effective_rect.right()
                and line_height > 0
            ):
                x = effective_rect.x()
                y += line_height + space_y

                next_x = x + item_size.width()
                line_height = 0

            if not test_only:
                item.setGeometry(
                    QRect(
                        x,
                        y,
                        item_size.width(),
                        item_size.height()
                    )
                )

            x = next_x + space_x
            line_height = max(line_height, item_size.height())

        return y + line_height - rect.y() + margins.bottom()
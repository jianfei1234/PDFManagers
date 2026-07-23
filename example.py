


from PDFManagers import PDFManager
import matplotlib.pyplot as plt
from reportlab.lib.colors import Color






if __name__ == '__main__':
    pdf = PDFManager('text',)
    pdf._defined_yejiao()
    pdf.yemei()

    # 添加段落
    paragraph = [[('dd换行d' * 30, )], [('dd换行d' * 30,)]]
    pdf.draw_multiple_styled_paragraphs(paragraph,
                                        max_width=400,
                                        border_color='red',
                                        gradient_start=Color(142 / 255, 182 / 255, 6 / 255, 150 / 255),
                                        gradient_end=Color(50 / 255, 109 / 255, 173 / 255, 55 / 255),
                                        gradient_direction='horizontal',
                                        line_dot=2)
    # 添加图片
    #pdf._add_picture(r"C:\Users\Administrator\Desktop\制作.png")
    plt.plot([0, 1], [0, 1])
    pdf._add_picture(plt)
    # 添加表格
    data = [['ddd', 'fgd\n\nggd', 'ss\ndf', 'dgdf', 'fff'], ['ddd', 'fgdggd', 'ssdf', 'dgdf', 'fff'],
            ['ddd', 'fg\ndggd', 'ssdf', 'dgdf', 'fff'], ['ddd', 'fgdggd', 'ssdfg\ngfdfgdf', 'dgdf', 'fff'],
            ['ddd', 'fgd|d', 'ssdf', 'dgdf', 'fff'], ['d|d|d', 'fgdggd', 'ssdf', 'dgdf', 'fff']]
    pdf.draw_table(data=data,
                   caption='dfdf',
                   note='fdf',
                   spans=[(0, 1, 0, 2), (2, 2, 2, 3)],
                   )

    pdf.save()



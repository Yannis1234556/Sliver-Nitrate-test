# import wx

# class MyFrame(wx.Frame):
#     def __init__(self):
#         super().__init__(None, title='Image Change with ComboBox', size=(400, 300))
        
#         self.panel = wx.Panel(self)

#         # Load initial image (ensure these paths are correct)
#         self.image1 = wx.Image('Magnify glas.PNG', wx.BITMAP_TYPE_PNG)
#         self.image2 = wx.Image('5cm^3 pipette.PNG', wx.BITMAP_TYPE_PNG)
#         self.image3 = wx.Image('Measuring cyclinder.PNG', wx.BITMAP_TYPE_PNG)

#         # Create StaticBitmap to display the image
#         self.image_bitmap = wx.StaticBitmap(self.panel, bitmap=self.image1.ConvertToBitmap(), pos=(50, 20))

#         # Create a ComboBox with different options
#         self.combo_box = wx.ComboBox(self.panel, choices=["Magnify", "Pipette", "Cyclinder"], pos=(50, 200), style=wx.CB_READONLY)
        
#         # Bind the event
#         self.combo_box.Bind(wx.EVT_COMBOBOX, self.on_choice)

#         self.Show()

#     def on_choice(self, event):
#         selected_option = self.combo_box.GetValue()
#         print("Selected:", selected_option)  # Debug statement

#         # Change the displayed image based on the selection
#         if selected_option == "Magnify":
#             self.image_bitmap.SetBitmap(self.image1.ConvertToBitmap())
#             print("Showing Image 1")  # Debug statement
#         elif selected_option == "Pipette":
#             self.image_bitmap.SetBitmap(self.image2.ConvertToBitmap())
#             print("Showing Image 2")  # Debug statement
#         elif selected_option == "Cyclinder":
#             self.image_bitmap.SetBitmap(self.image3.ConvertToBitmap())
#             print("Showing Image 3")  # Debug statement

#         # Refresh the panel to show the new image
#         self.panel.Layout()  # Adjust the layout

# if __name__ == "__main__":
#     app = wx.App(False)
#     frame = MyFrame()
#     app.MainLoop()


import wx

class MyFrame(wx.Frame):
    def __init__(self, *args, **kw):
        super(MyFrame, self).__init__(*args, **kw)
        self.panel = MyPanel(self)
        self.SetSize((400, 300))
        self.SetTitle("Slow Color Fill Example")
        self.Show()

class MyPanel(wx.Panel):
    def __init__(self, parent):
        super(MyPanel, self).__init__(parent)
        self.current_width = 0  # Initial width of the filled area
        self.target_width = self.GetSize().width  # Full width of the panel
        self.fill_color = wx.Colour(0, 255, 0)  # Green color
        self.timer = wx.Timer(self)
        
        # Bind the paint event to the OnPaint method
        self.Bind(wx.EVT_PAINT, self.OnPaint)
        
        # Bind the timer event to the OnTimer method
        self.Bind(wx.EVT_TIMER, self.OnTimer, self.timer)
        
        self.timer.Start(50)  # Timer interval in milliseconds

    def OnPaint(self, event):
        # Create a device context (DC)
        dc = wx.PaintDC(self)
        
        # Set the brush with the chosen color
        brush = wx.Brush(self.fill_color)
        dc.SetBrush(brush)
        
        # Fill the rectangle with the brush (full height, current width)
        dc.DrawRectangle(0, 0, self.current_width, self.GetSize().height)

    def OnTimer(self, event):
        if self.current_width < self.target_width:
            self.current_width += 2  # Increase the width
            self.Refresh()  # Trigger a repaint
        else:
            self.timer.Stop()  # Stop the timer when filled

app = wx.App(False)
frame = MyFrame(None)
app.MainLoop()
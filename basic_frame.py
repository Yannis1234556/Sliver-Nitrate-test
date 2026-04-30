import wx

# class MyFrame(wx.Frame):
#     def __init__(self):
#         super().__init__(parent=None, title='My Basic Frame')
#         self.SetSize(400, 300)  # Set the size of the frame
#         self.Center()            # Center the frame on the screen

#         # Create a panel
#         panel = wx.Panel(self)
#         # Add a simple text label
#         text = wx.StaticText(panel, label='Hello, wxPython!', pos=(100, 100))

#         self.Show()  # Show the frame

# if __name__ == '__main__':
#     app = wx.App(False)  # Create a new app, False means no redirecting stdout/stderr
#     frame = MyFrame()    # Create a new frame
#     app.MainLoop()       # Start the event loop

class BasicFrame(wx.Frame):
    def __init__(self):
        super().__init__(None, title='Basic Frame', size=(500,500))
        self.panel = wx.Panel(self)
        self.Show()

if __name__ == "__main__":
    app = wx.App(False)
    frame = BasicFrame()
    app.MainLoop()

import wx
import math

#A color result table/database to make it easier to search up and present the combinations of any two chemicals
#This table is build in a 2D-array
#Index 0 = Silver Nitrate (AgNO3), for both i and j
#Index 1 = Sodium Chloride (NaCl), for both i and j
#Index 2 = Sodium Bromide (NaBr), for both i and j
#Index 3 = Sodium Iodide (NaI), for both i and j
colour_result_table = [
    ["colorless-AgNO3", "white", "cream", "lightyellow"],
    ["white", "colorless-Cl", "colorless", "yellow"],
    ["cream", "colorless", "colorless-Br", "yellow"],
    ["lightyellow", "yellow", "yellow", "yellow"]
]

#Setting the frame function as class
class BasicFrame(wx.Frame):
    # Initialising the frame
    def __init__(self):
        # #Building the frame
        super().__init__(None, title="Silver Nitrate Test simulator", size=(1000, 750))

        self.panel = wx.Panel(self)
        self.apparatus_menu = wx.ComboBox(self.panel, choices=["5cm^3 pipette", "50ml Measuring Cylinder"], pos=(50,50), style=wx.CB_READONLY)

        # Set the background color of the panel/frame
        self.panel.SetBackgroundColour(wx.Colour(173, 216, 230, 255))  # Light blue colour

        # #Loading the image 
        self.beaker_image = wx.Image('new_250ml_beaker.PNG', wx.BITMAP_TYPE_PNG)
        # #Resize the image inside frame
        self.beaker_image = self.beaker_image.Rescale(1000, 1000)
        # Converting the image into bitmap ans set the image position
        self.beaker_bitmap = wx.StaticBitmap(self.panel, bitmap=self.beaker_image.ConvertToBitmap(), pos=(30,50))

        #Loading the image 
        self.cylinderSilverNitrate_image = wx.Image('Measuring Cylinder + Silver Nitrate.PNG', wx.BITMAP_TYPE_PNG)
        #Resize the image inside frame
        self.cylinderSilverNitrate_image = self.cylinderSilverNitrate_image.Rescale(100, 220)

        #Loading the image 
        self.cylinderSodiumChlorideOrBromine_image = wx.Image('Measuring Cylinder + Sodium Chloride or Sodium Bromide.PNG', wx.BITMAP_TYPE_PNG)
        #Resize the image inside frame
        self.cylinderSodiumChlorideOrBromine_image = self.cylinderSodiumChlorideOrBromine_image.Rescale(100, 220)
    
        #Loading the image 
        self.cylinderSodiumIodide_image = wx.Image('Measuring Cylinder + Sodium Iodide.PNG', wx.BITMAP_TYPE_PNG)
        #Resize the image inside frame
        self.cylinderSodiumIodide_image = self.cylinderSodiumIodide_image.Rescale(100, 220)
       
        #Loading the image 
        self.pipetteSilverNitrate_image = wx.Image('Pipette + Silver Nitrate.PNG', wx.BITMAP_TYPE_PNG)
        #Resize the image inside frame
        self.pipetteSilverNitrate_image = self.pipetteSilverNitrate_image.Rescale(150, 200)
       
        #Loading the image 
        self.pipetteSodiumChlorideOrBromine_image = wx.Image('Pipette + Sodium Chloride or Sodium Bromide.PNG', wx.BITMAP_TYPE_PNG)
        #Resize the image inside frame
        self.pipetteSodiumChlorideOrBromine_image = self.pipetteSodiumChlorideOrBromine_image.Rescale(150, 200)
       
        #Loading the image 
        self.pipetteSodiumIodide_image = wx.Image('Pipette + Sodium iodide.PNG', wx.BITMAP_TYPE_PNG)
        #Resize the image inside frame
        self.pipetteSodiumIodide_image = self.pipetteSodiumIodide_image.Rescale(150, 200)

        #Setting the intial position of the showing bitmap
        self.image_pos = ((100, 200))
        #Convert the showing image into a bitmap and stating it's position 
        self.showing_bitmap = wx.StaticBitmap(self.panel, bitmap=self.pipetteSilverNitrate_image.ConvertToBitmap(), pos = self.image_pos)
        # Keep track of the current image
        self.current_image = self.pipetteSilverNitrate_image
        #Initial angle for rotation
        self.angle = 0
       
        #Loading the image 
        self.magnify_image = wx.Image('Magnify glas.PNG', wx.BITMAP_TYPE_PNG)
        #Resize the image inside frame
        self.magnify_image = self.magnify_image.Rescale(150, 150)
        # Converting the image into bitmap ans set the image position
        self.magnify_bitmap = wx.StaticBitmap(self.panel, bitmap=self.magnify_image.ConvertToBitmap(), pos=(750,450))

        #Create a read-only apparatus dropdown menu and positioning it
        self.apparatus_menu = wx.ComboBox(self.panel, choices=["5cm^3 pipette", "50ml Measuring Cylinder"], pos=(50,50), style=wx.CB_READONLY)
        self.apparatus_menu.Bind(wx.EVT_COMBOBOX, self.on_choice)

        #Create another read-only chemical dropdown menu and positioning it
        self.chemical_menu = wx.ComboBox(self.panel, choices=["Silver Nitrate (AgNO3)", "Sodium Chloride (NaCl)", \
                                                               "Sodium Bromide (NaBr)", "Sodium Iodide (NaI)"], pos=(750,50),\
                                                               style=wx.CB_READONLY)
        self.chemical_menu.Bind(wx.EVT_COMBOBOX, self.on_choice)

        # Create a tip box button
        self.tipBox_button = wx.Button(self.panel, label="Tip Box", pos=(10,10))
        # Binding this button to a defined function
        self.tipBox_button.Bind(wx.EVT_BUTTON, self.on_tipBox_button)

        # Create a clear button
        self.clear_button = wx.Button(self.panel, label="Clear Solution", pos=(450,650))
        # Binding this button to a defined function
        self.clear_button.Bind(wx.EVT_BUTTON, self.on_clear_button)

        # Create a experiment rules button
        self.rules_button = wx.Button(self.panel, label="Rules on use of Chemicals", pos=(775,90))
        # Binding this button to a defined function
        self.rules_button.Bind(wx.EVT_BUTTON, self.on_rules_button)

        self.print_message = ("---") #Assiging a varible for the current mixture message when the program first runned

        #Showing the message on screen to the user and styling it to the center 
        self.color_box = wx.StaticText(self.panel, label=(f"Current Mixture Colour:\n \n{self.print_message}"), style=wx.ALIGN_CENTER) 
        self.color_box.SetForegroundColour(wx.Colour(0, 0, 0))  #Text color of the message 
        self.color_box.SetPosition((405, 75))  #Position of the message box on screen

        # Set a thicker font for the message box
        font = wx.Font(16, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        self.color_box.SetFont(font) #Set the new front on the message for the user on screen 

        # Map string to wx.Colour with different chemical choice
        self.colour_map = {
          'Silver Nitrate (AgNO3)': wx.Colour(224, 122, 39, 0), #Brown but with 0 transparency, so it is transparent 
          'Sodium Chloride (NaCl)': wx.Colour(255, 100, 0, 0), #Red but with 0 transparency, so it is transparent 
          'Sodium Bromide (NaBr)': wx.Colour(255, 0, 0, 0), #Red but with 0 transparency, so it is transparent 
          'Sodium Iodide (NaI)': wx.Colour(248, 220, 80, 255), #Orangy Yellow
        }

        # Create a sizer and add the combo box
        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(self.apparatus_menu, 0, wx.ALL | wx.CENTER, 10)
        sizer.Add(self.chemical_menu, 0, wx.ALL | wx.CENTER, 10)  #Center the chemical dropdown menu
        sizer.Add(self.tipBox_button, 0, wx.ALL | wx.CENTER, 10)  # Center the button 
        sizer.Add(self.clear_button, 0, wx.ALL | wx.CENTER, 10)  # Center the button
        sizer.Add(self.rules_button, 0, wx.ALL | wx.CENTER, 10)  #Center the button

        #Bind mouse events to the panel
        self.panel.Bind(wx.EVT_LEFT_DOWN, self.on_left_down) #Bind the clicking event to the panel
        self.panel.Bind(wx.EVT_LEFT_UP, self.on_left_up) #Bind the unclick event to the panel
        self.panel.Bind(wx.EVT_MOTION, self.on_mouse_move) #Bind the mouse moving/dragging event to the panel
        self.panel.Bind(wx.EVT_PAINT, self.on_paint) #Bind paint/colour event to the panel

        #Constructing a container within the planer 
        self.container_x = 315  # X position of the container
        self.container_y = 410  # Y position of the container
        self.container_width = 355  # Width of the container
        self.container_height = 180  # Height of the container

        #Variables to track dragging states        
        self.dragging = False #Track the state of if anything on the screen is being dragged 
        self.dragged_bitmap = None #Track if there is a dragging bitmap
        self.last_position = None #Track the last position of the image being dragged

        self.is_dragging_magnifying = False  #Track if the magnifying image is being dragged
        self.is_dragging_pipette = False  #Track if the magnifying image is being dragged
        self.is_dragging_apparatus = False #Track if the apparatus image is being dragged 
        self.magnify_state = False #Track the state of if the magnify bitmap is being clicked 
        self.current_image_type = "pipette" #Track the current apparatus type - from what the user is currently choosing 

        self.steps = 100  # Number of steps in the colour change transition
        self.current_step = 0 #The initial steps before the colour change transition starts 
        self.current_height = 0  # Initial height of the filled area
        self.fill_color =  wx.Colour(224, 122, 39, 0) #Assign a variable to keep track of the current filling colour 
        self.fill_colour_active = False # Fill the rectangle with the brush only if dragging is active
        self.timer = wx.Timer(self)
        # Bind the timer event to the OnTimer method
        self.Bind(wx.EVT_TIMER, self.OnTimer, self.timer) 

        self.original_colour = wx.Colour(224, 122, 39, 255) #Assign a variable to keep track of the chemical's original colour
        self.solution_index = 0 #Assign a variable to keep track of the user chosen chemical's index inside the chemical dropdown menu
        self.current_index = self.solution_index #Assign a variable to keep track of the current using chemical's index, used for the result table later
        self.previous_index = self.current_index #Assign a variable to keep track of the previous using chemical's index, used for the result table later
        self.is_rectangle_drawn = False #Assign a boolean variable to keep track of whether the container(rectangle) is empty or not
        self.track_previous_filled_color = wx.Colour(255, 0, 0, 255) #Assign a vairble to track the previous added chemical color (original)

        self.limitation_count = 0 #Keep track of the total number of chemical added before the limitation
        self.message_shown = False #Assign a boolean variable to keep track of if the reach maximum message is shown or not 

        self.first_added_chemical = "" #Assign a variable to keep track of the name of the first added chemical inside the beaker/container
        self.second_added_chemical = "" #Assign a variable to keep track of the name of the second added chemical inside the beaker/container
        self.current_selected_chemical = "Silver Nitrate (AgNO3)" #Assign a global variable to keep track of the current choice of chemical
        self.chemical_choice = "" #Assign another global variable to keep track of the choice of chemical from the chemical dropdown menu
        self.apparatus_state = False #Assign a boolean variable to keep track of the dragging states of any apparatus image 
        self.track_color = wx.Colour(255,255,255,0) #Assign a vairble to keep track of the color filling in the container/beaker at all time
        self.total_count = 0 #Assign a used chemcial counter to keep track of the total number of chemical usage

        #Showing the frame 
        self.Show()

    #Confirming the user selected choice - apparatus and chemical
    def on_choice(self, event):
        # Get the selected choice of apparatus
        selected_apparatus = self.apparatus_menu.GetValue()
        # Get the selected choice of chemical
        selected_chemical = self.chemical_menu.GetValue()
        #print(f'Selected color: "{selected_chemical}"')  # Debugging line

        # Change the displayed image based on the selection
        # Change on apparatus base on the user selection
        if selected_apparatus == "5cm^3 pipette":
            #Change on the chemical based on the user selection
            if selected_chemical == "Silver Nitrate (AgNO3)":
              # Keep track of the current image
              self.current_image = self.pipetteSilverNitrate_image
              self.solution_index = 0 #Assign index for each chemical
            elif selected_chemical == "Sodium Chloride (NaCl)": 
              # Keep track of the current image
              self.current_image = self.pipetteSodiumChlorideOrBromine_image
              self.solution_index = 1 #Assign index for each chemical
            elif selected_chemical == "Sodium Bromide (NaBr)": 
              # Keep track of the current image
              self.current_image = self.pipetteSodiumChlorideOrBromine_image
              self.solution_index = 2 #Assign index for each chemical
            elif selected_chemical == "Sodium Iodide (NaI)":
              # Keep track of the current image
              self.current_image = self.pipetteSodiumIodide_image
              self.solution_index = 3 #Assign index for each chemical
            self.current_image_type = "pipette" #To keep track that the bitmap being selected is a pipette
        # Change on apparatus based on the user selection
        elif selected_apparatus == "50ml Measuring Cylinder":
            # Change on the chemical based on the user selection 
            if selected_chemical == "Silver Nitrate (AgNO3)":
              # Keep track of the current image
              self.current_image = self.cylinderSilverNitrate_image
              self.solution_index = 0 #Assign index for each chemical
            elif selected_chemical == "Sodium Chloride (NaCl)": 
              # Keep track of the current image
              self.current_image = self.cylinderSodiumChlorideOrBromine_image
              self.solution_index = 1 #Assign index for each chemical
            elif selected_chemical =="Sodium Bromide (NaBr)":
              # Keep track of the current image
              self.current_image = self.cylinderSodiumChlorideOrBromine_image
              self.solution_index = 2 #Assign index for each chemical
            elif selected_chemical == "Sodium Iodide (NaI)":
              # Keep track of the current image
              self.current_image = self.cylinderSodiumIodide_image
              self.solution_index = 3 #Assign index for each chemical
            self.current_image_type = "Measuring Cylinder" #To keep track that the bitmap being selected is a measuring cylinder

        self.chemical_choice = selected_chemical #Update chemical choice variable to the currently selected chemical 
        self.current_selected_chemical = selected_chemical #Update current selected chemical varible to the currently selected chemical 

        #If the user is using the same type of chemical and the container is empty 
        if not self.is_rectangle_drawn:
           #leading to no unnessary colour change 
           self.previous_index = self.solution_index #The previous chemical index became the user chosen chemical index
           self.current_index = self.solution_index #The current chemical index became the user chosen chemical index
           #Recount the numbers of times that user can pour the chemical into the container 
           self.limitation_count = 0

        #To keep track of the index of the previous used chemical
        self.previous_index = self.current_index

        #Covert the chosen apparatus and chemical into bitmap and show it to the audience 
        self.showing_bitmap.SetBitmap(self.current_image.ConvertToBitmap())

        #To keep track of the original filling colour of the chosen chemical by the user
        self.original_colour = self.colour_map.get(selected_chemical, None)

        #Mapping the correct colour depending on the selected_chemcial
        self.fill_color = self.colour_map.get(selected_chemical, None)

        self.angle = 0 #Set initial angle of the image as 0

        self.Refresh()  # Refresh the panel

        # Refresh the panel to show the new image
        self.panel.Layout()  # Adjust the layout

    #Define function on clicking event 
    def on_left_down(self, event):

        #Get the position of the click on screen
        click_x, click_y = event.GetPosition()
        #Allows the bitmap be at the same position of the dragging image 
        bitmap_pos = self.image_pos 
        #Get the bitmap size
        bitmap_size = (self.current_image.GetWidth(), self.current_image.GetHeight())

        # Check if the click is inside pipette_bitmap
        if self.showing_bitmap.GetPosition().x <= event.GetX() <= self.showing_bitmap.GetPosition().x + self.showing_bitmap.GetSize().GetWidth() and \
           self.showing_bitmap.GetPosition().y <= event.GetY() <= self.showing_bitmap.GetPosition().y + self.showing_bitmap.GetSize().GetHeight():
           self.is_dragging_apparatus = True # The user is now dragging the apparatus image 
           self.apparatus_state = True #Updating the state of the dragging of apparatus image
           #Self dragging starts, showing_bitmap/apparatus image is being dragged
           self.dragging = True
           #Magnify is not the one being dragged
           self.magnify_state = False
           #self.showing_bitmap (apparatus) is being dragged
           self.dragged_bitmap = self.showing_bitmap
           #Update the last_position of the image to the position of the current event 
           self.last_position = event.GetPosition()
           #Check if the pipette type of apparatus is being choosen
           if self.current_image_type == "pipette" and self.dragging:
              #If yes, change the dragging state of pipette to True 
              self.is_dragging_pipette = True
            # Check if the click is inside the showing bitmap
            # Make sure that is the apparatus image that was being dragged by the user
            # In this case, the apparatus type - measuring cylinder would be the one being dragged 
           if self.is_dragging_pipette == False and (bitmap_pos[0] <= click_x <= bitmap_pos[0] + bitmap_size[0] and
              bitmap_pos[1] <= click_y <= bitmap_pos[1] + bitmap_size[1]):
              #Indicate one thing on the screen, in this case the apparatus image, is being dragged
              self.dragging = True
              #Update the last_position of the image to the position of the current event 
              self.last_position = event.GetPosition() # Record the initial position
              self.angle = 120 #Rotate the measuring cylinder to 120 degrees when click, to imitate the action of pouring chemical from the measurng cylinder 

        # Check if the click is inside magnify_bitmap
        elif self.magnify_bitmap.GetPosition().x <= event.GetX() <= self.magnify_bitmap.GetPosition().x + self.magnify_bitmap.GetSize().GetWidth() and \
             self.magnify_bitmap.GetPosition().y <= event.GetY() <= self.magnify_bitmap.GetPosition().y + self.magnify_bitmap.GetSize().GetHeight():
            #Self dragging starts, the magnify bitmap is being dragged 
            self.dragging = True
            #Magnify bitmap is being dragged 
            self.dragged_bitmap = self.magnify_bitmap
            #Update the last_position of the image to the position of the current event
            self.last_position = event.GetPosition()
            # Magnify image is being dragged
            # To help track which image is being dragged 
            self.is_dragging_magnifying = True
            #State that the magnify bitmap is being dragged now 
            self.magnify_state = True

        # Check if the current image type is the measuring cylinder
        # Make sure that is the apparatus image that was being dragged by the user
        # Make sure that something on the screen is being dragged 
        # In this case, the measuring cylinder apparatus type image is being dragged
        if self.dragging and self.current_image_type == "Measuring Cylinder" and self.is_dragging_magnifying == False:
            #Set a specific angle when dragging starts 
            self.angle = 120 #Rotate the measuring cylinder to 120 degrees when dragged, to imitate the action of pouring chemical from the measurng cylinders

        if self.is_dragging_apparatus: #Only when the apparatus is being dragged - the color starts filling withiin the beaker 
         self.fill_colour_active = True # Keep the fill color active

        #Start filling the container once the apparatus image got dragged 
        if self.current_height < self.container_height and self.dragging == True and self.is_dragging_magnifying == False:
          self.timer.Start(100) #Start filling the container

    #Defined function on the unclick event to the panel
    def on_left_up(self, event):
        # Check if the current image type is the measuring cylinder
        # Make sure that is the apparatus image that was being dragged by the user
        # In this case, the apparatus type - measuring cylinder would be the one being dragged 
        if self.current_image_type == "Measuring Cylinder" and self.is_dragging_magnifying == False:
           # Reset the angle back to original (0 degrees) when dragging stops
           self.angle = 0  # Return the image to the original angle when unclick, to imitate the action after pouring chemical from the measurng cylinder 
           self.showing_bitmap.SetBitmap(self.current_image.ConvertToBitmap())  # Reset to original image
           self.Refresh()  # Refresh the panel to redraw the image

        #Stop dragging
        self.dragging = False
        self.is_dragging_magnifying = False
        #Nothing is being dragged on screen 
        self.dragged_bitmap = None 
        self.timer.Stop()  # Stop the timer when dragging ends

    def on_mouse_move(self, event):

        # Get the current position
        current_position = event.GetPosition()

        # When something on screen is being dragged 
        if self.dragging:
            #When something on screen is being dragged and the thing being dragged is an image 
            if self.dragging and self.dragged_bitmap:
              # Calculate the distance different from the last position and the current position of the mouse move 
              delta_x = current_position.x - self.last_position.x
              delta_y = current_position.y - self.last_position.y
            
              # Calculate the new position of the image being dragged 
              new_x = self.dragged_bitmap.GetPosition().x + delta_x
              new_y = self.dragged_bitmap.GetPosition().y + delta_y

              # Get frame size and to ensure the image stays within bounds
              frame_size = self.GetSize()
              # Get the bitmap - being dragged - size 
              bitmap_size = self.dragged_bitmap.GetSize()

              # calculate the boudaries of the futherest away the bitmap can go within the frame (both width and height)
              # Calculating the x-axis
              if new_x < 0:
                  new_x = 0
              elif new_x + bitmap_size.width > frame_size.width:
                  new_x = frame_size.width - bitmap_size.width
 
              #Clculating the y-axis
              if new_y < 0:
                  new_y = 0
              elif new_y + bitmap_size.height > frame_size.height:
                  new_y = frame_size.height - bitmap_size.height
              
              # Inidicate the image position to the calculated new position
              self.image_pos = (new_x, new_y)

              # Set the dragging bitmap to the new position that was just calculated
              self.dragged_bitmap.SetPosition((new_x, new_y))

              # update last positions
              self.last_position = current_position

        # Refresh the panel to make sure that the image being dragged follow the user mouse movement 
        self.panel.Refresh()

    #Confirm the user click on the tip box and show the information 
    #In this case, showing the explanation of the experiment in text-base
    def on_tipBox_button(self, event):
        wx.MessageBox( ####CHANGE
            "Hope this helps with your understanding! :)"
            , "The Silver(Ag+) inside the Silver Nitrate will reacts with haildes ions, Chloride ions (Cl-), Bromide ions (Br-) and Iodide ions (I-), " 
            "forming white, cream and pale yellow percipitate respectively. "
            "If a solution contains two or more haildes ions, a mixture of their's solution colour will be formed. (e.g. If both Chloride ions and Iodide ions "
            "are happened to be in the same solution, as Chloride has a colourless solution and Iodide has a yellow solution, the final appearance of the "
            "solution will be yellow (a mixture of colourless and yellow)", wx.OK | wx.ICON_INFORMATION
        )
      
    #The user would be able to view the rules on the use of chemical when they click this rules button 
    def on_rules_button(self, event):
        wx.MessageBox(
              "You can only add two different chemicals together in each experiment!!"
            , "Rules on the use of chemicals!", wx.OK | wx.ICON_INFORMATION
        )

    #The user would be able to view the reached maximum message when they click this rules button 
    def show_message(self, event=None):
        wx.MessageBox(
              "Please press the Clear Solution button to perform a new experiment"
            , "You have reached the maximum times of adding different chemicals!", wx.OK | wx.ICON_INFORMATION
        )

    # Defined function on painting/drawing inside the panel 
    def on_paint(self, event):
        # Create a device context (DC)
        dc = wx.PaintDC(self.panel)

        # Check if the current image type is the measuring cylinder
        # Check that the magnify image is not being dragged or clicked and so to make sure the image won't appears when the magnify image got dragged
        # In this case, the measuring cylinder apparatus type image is being selected on screen by the user
        if self.magnify_state == False and self.is_dragging_magnifying == False and self.current_image_type == "Measuring Cylinder":
          # Create a variable to draw/paint a new image in to the panel 
          dc = wx.PaintDC(self.panel)
          # Call another defined function to draw the image 
          self.draw_image(dc)

        #Updating the vairiable self.first_added_chemical and self.second_added_chemical with the first and second type of chemical added inside the beaker
        #The condition was set if the apparatus image is being dragged and no chemical has yet been added to the beaker 
        if self.apparatus_state == True and self.first_added_chemical == "":
           #Another condition stating if the variable self.cuurent_selected_chemical is empty (happend when the user just clicked the Clear button)
           if self.current_selected_chemical == "":
              #The vairbale self.first_added_chemical will be updated to the value store in the self.chemical_choice variable, which is the currently selected
              #chemical 
              self.first_added_chemical = self.chemical_choice
           else:
              #The vairbale self.first_added_chemical will be updated to the value store in the self.current_selected_chemical variable, which is the currently 
              #chemical selected
              self.first_added_chemical = self.current_selected_chemical
        #Elif the aparatus image is being dragged and te variable self.seconf_added_chemical is empty and the current selected chemical is not the same as the 
        #first added chemical 
        elif self.apparatus_state == True and self.second_added_chemical == "" and self.current_selected_chemical != self.first_added_chemical:
              #The vairbale self.second_added_chemical will be updated to the value store in the self.current_selected_chemical variable, which is the currently 
              #chemical selected
           self.second_added_chemical = self.current_selected_chemical 
        self.apparatus_state = False  #Update the state of the dragging of apparatus image to stop this action from continuinuing

        # Add one to the vairable self.total_count when the user is adding a different chemical from the previous added one into the beaker/container
        # This counter is to count the total number of chemical usage, once the user is adding a different chemical from the previous one, the total number of 
        # chemical usage will be incremented by 1
        # The condition of this if-statement meant if the apparatus image is being dragged and the colour/chemical adding now is different from the color/
        # chemical added previously and the beaker is not empty
        if (self.is_dragging_apparatus and self.track_previous_filled_color != self.original_colour and self.is_rectangle_drawn): 
           self.total_count = self.total_count + 1 #Updating the variable self.total_count 

        #An if statement to make the color inside the container to not change immediatly to the result colour when another chemical was chosen in the dropdown menu
        #, but only change when the other chemical was dragged/ added into the beaker/container
        #Make sure that the beaker is not empty when adding one to the self.limitation_count variable, so the self.limitation_count won't be added to 1 when the user is only selecting 
        # which chemicla to use at first
        if (self.is_dragging_apparatus and self.track_previous_filled_color != self.original_colour and self.is_rectangle_drawn):
            self.is_dragging_apparatus = False
            #Only increment the self.limitation_count vairable if the user is adding a thrid type of chemical (not the same chemcial as they added for the first and second 
            #time)
            if (self.current_selected_chemical != self.first_added_chemical and self.current_selected_chemical != self.second_added_chemical):
               self.limitation_count = self.limitation_count + 1 #To make the self.limitation_count + 1 only if the previous added chemical/color is different from the currently adding one

        #Finding the result of the colour change through the result table by using the previous index and the current index 
        result_colour = colour_result_table[self.previous_index][self.current_index]

        #tracking the result of the mixed colour of tewo different chemicals through the colour map 
        if result_colour == "colorless-AgNO3":
           self.fill_color = wx.Colour(224, 122, 39, 0) #Set the new result colour as the current filling colour
        elif result_colour == "white":
           self.fill_color = wx.Colour(255, 255, 255, 255) #Set the new result colour as the current filling colour
        elif result_colour == "cream":
           self.fill_color = wx.Colour(255, 250, 217, 255) #Set the new result colour as the current filling colour
        elif result_colour == "yellow":
           self.fill_color = wx.Colour(248, 220, 80, 255) #Set the new result colour as the current filling colour
        elif result_colour == "lightyellow":
           self.fill_color = wx.Colour(255, 250, 189, 255) #Set the new result colour as the current filling colour
        elif result_colour == "colorless":
           self.fill_color = wx.Colour(255, 101, 0, 0) #Set the new result colour as the current filling colour
        elif result_colour == "colorless-Cl":
           self.fill_color = wx.Colour(255, 200, 0, 0) #Set the new result colour as the current filling colour
        elif result_colour == "colorless-Br":
           self.fill_color = wx.Colour(255, 300, 0, 0) #Set the new result colour as the current filling colour

        #If the self.total_count is over or equal to 2 means that an experiment has been done, but the user is still adding the two types of chemical that
        #are used in the experiment into the beaker 
        if self.total_count >= 2:
           self.fill_color = self.track_color #Update the colour filling into the beaker to stay the same from the experiment done earlier 

        # # Set the brush with the chosen color
        brush = wx.Brush(self.fill_color)
        # print(f"{self.fill_color}")
        dc.SetBrush(brush)

        # Fill the rectangle with the brush only if dragging is active
        if self.fill_colour_active and self.limitation_count <= 1: 
            # Draw and Fill the rectangle with the brush inside the container
            dc.DrawRectangle(self.container_x, 
                           self.container_y + self.container_height - self.current_height, 
                           self.container_width, self.current_height)
          
            self.is_rectangle_drawn = True #The reactangle/container is now drawn, update the boolean variable of whether the rectangle is drawn or not 
            # print(f"the current filling colour is {self.fill_color}") #Debugging line
            
            if self.is_dragging_apparatus == True:
              #Get hold of the current chemical/color index that got added to the container 
              self.current_index = self.solution_index

            #When the container is not empty and the apparatus image is being dragged 
            if self.is_rectangle_drawn and (self.is_dragging_apparatus == True and self.is_dragging_magnifying == False):
             if self.fill_color == wx.Colour(255, 255, 255, 255): #Detecting the colour within the beaker/container
               self.print_message =("White Percipitate") #Update current mixture message 
             elif self.fill_color == wx.Colour(255, 250, 217, 255): #Detecting the colour within the beaker/container
               self.print_message =("Cream Percipitate") #Update current mixture message 
             elif self.fill_color == wx.Colour(255, 250, 189, 255): #Detecting the colour within the beaker/container
               self.print_message =("Yellow Percipitate") #Update current mixture message 
             elif self.fill_color == wx.Colour(248, 220, 80, 255): #Detecting the colour within the beaker/container
               self.print_message =("Yellow Solution") #Update current mixture message 
             elif self.fill_color == wx.Colour(224, 122, 39, 0): #Detecting the colour within the beaker/container
               self.print_message =("Colourless Solution") #Update current mixture message 
             #Detecting the colour within the beaker/container
             elif self.fill_color == wx.Colour(255, 101, 0, 0) or self.fill_color == wx.Colour(255, 200, 0, 0) or self.fill_color == wx.Colour(255, 300, 0, 0):
               self.print_message =("Colourless Solution")#Update current mixture message 
             else:
               self.print_message =("---") #Debugging line, if the colour within the beaker is undeteckable, then show --- as the message shown to the user

            self.track_color = self.fill_color #Update the variable self.track_color to the current filling result colour  

            self.color_box.SetLabel(f"Current Mixture Colour:\n \n{self.print_message}") #Showing the new updated current mixture message to the user on screen

        #Else if the user wanted to add a thrid chemical into the container/beaker and the error message has not been shown to the user bfore (in this experiment),
        # then the error message will be shown to the user
        elif self.limitation_count >1 and self.message_shown == False:
           wx.CallAfter(self.show_message) # Showing the error message to the user
           self.message_shown = True # Updating the variable self.message_shown to True as it just shown it tho the user 
           #Update the current mixture message as the beaker will get emptied automatically to stop the user from adding the third chemical
           self.print_message =("---")
           self.color_box.SetLabel(f"Current Mixture Colour:\n \n{self.print_message}") #Showing the new updated current mixture message to the user on screen

        # Refresh the panel to trigger a paint event
        self.Refresh()

        #Updating the tracking variable to track the previously added chemical self colour 
        self.track_previous_filled_color = self.original_colour
    
    # Definied function on drawing an image 
    def draw_image(self, dc):

        # Check that something on screen is being dragged
        # Check that the magnify image is not being dragged or clicked and so to make sure the image won't appears when the magnify image got dragged
        # In this case, the measuring cylinder apparatus type image is being dragged
        if self.dragging and self.is_dragging_magnifying == False and self.magnify_state == False:
           # Create and draw the rotated image
           # Imitate the action of pouring chemical from the measurng cylinder
           rotated_image = self.current_image.Rotate(math.radians(self.angle), (self.current_image.GetWidth() // 2, self.current_image.GetHeight() // 2))

           # Convert the rotated image to a bitmap
           rotated_bitmap = rotated_image.ConvertToBitmap()
        
           # Update the StaticBitmap with the new bitmap
           self.showing_bitmap.SetBitmap(rotated_bitmap)

           # Draw the rotated bitmap at the updated/new position
           dc.DrawBitmap(rotated_bitmap, self.image_pos[0], self.image_pos[1], True)

        else:
           # If not dragging, draw the original image
           original_bitmap = self.current_image.ConvertToBitmap()
           # Draw the original bitmap at the updated/new position
           dc.DrawBitmap(original_bitmap, self.image_pos[0], self.image_pos[1], True)

    #Comfirm the user click on the clear box and clear all the solution(mixture) inside beaker
    def on_clear_button(self,event):
        self.fill_colour_active = False  # Reset colour fill level
        self.current_height = 0 #Reset the height of filled colour
        # leading to no unnessary colour change 
        self.current_index = self.solution_index #The current chemical index became the user current chosen chemical index
        self.previous_index = self.solution_index #The previous chemical index became the user current chosen chemical index       
        self.print_message =("---") #Update the current mixture colour when the clear button is clicked, because the beaker will be emptied 
        self.color_box.SetLabel(f"Current Mixture Colour:\n \n{self.print_message}") #Showing the updated current mixture message to the user on screen
        self.limitation_count = 0 #Recount the total number of times that chemical can be added to the container before the limitation got triggered
        self.message_shown = False #When restarting the experiment, the message is not shown to they user yet, so set as False
        self.apparatus_state = False #When restarting the experiment, the apparatus image are not being dragged, so the apparatus dragging state is set to False
        self.first_added_chemical = "" #The beaker is empty when the clear button is clicked, therefore there is no first added chemical 
        self.second_added_chemical = "" #The beaker is empty when the clear button is clicked, therefore there is no second added chemical 
        #The current selected chemical is set empty in order to help with the tracking of the first and second added chemical throughout the program
        self.current_selected_chemical = "" 
        self.track_color = wx.Colour(255,255,255,0) #Reset the current result colour
        self.total_count = 0 #Reset the total number of chemical usage counter
        self.is_rectangle_drawn = not self.is_rectangle_drawn #The container is empty, so change state of the boolean variable 
        self.panel.Refresh()  # Refresh the panel to clear any visible solution

    def OnTimer(self, event):
          # Gradually increase the fill height
          if self.current_height < self.container_height:
               self.current_height += 2  # Increase the height
               self.Refresh()  # Trigger a repaint
          else:
              self.timer.Stop()  # Stop the timer when filled (when the container is full)

          #Debugging if-statement 
          #Limiting the maximum steps on the colour change animation
          if self.current_step < self.steps:
             self.current_step += 4 #The steps of each colour change 
             self.Refresh()  # Trigger a repaint

#Run the GUI application in wxPython
#Calling the whole program out
if __name__ == "__main__":
    # Create an instance of the wx.App class
    # This initializes the wxPython application. The `False` argument indicates that, the application should not redirect stdout/stderr to a window
    app = wx.App(False)
    # Create an instance of the BasicFrame classs
    # This calls the constructor of the BasicFrame class which sets up the main window and its components
    frame = BasicFrame()
    # Start the main event loop of the application
    # This method call keeps the application running and responsive to user input, processing events until the user closes the window
    app.MainLoop()
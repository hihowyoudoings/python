class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self) -> None:
        """
        Method to initialize the tv instance 
        """
        self.status = False
        self.muted = False
        self.volume = Television.MIN_VOLUME
        self.channel = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        Method to power on and off the tv
        """
        if self.status:
            self.status = False
        else:
            self.status = True

    def mute(self) -> None:
        """
        Method to mute and unmute the tv
        """
        if self.status:
            if self.muted:
                self.muted = False
            else:
                self.muted = True

    def channel_up(self) -> None:
        """
        Method to increase the tv channel
        """
        if self.status:
            if self.channel == Television.MAX_CHANNEL:
                self.channel = Television.MIN_CHANNEL
            else:
                self.channel += 1 
    
    def channel_down(self) -> None:
        """
        Method to decrease the tv channel
        """
        if self.status:
            if self.channel == Television.MIN_CHANNEL:
                self.channel = Television.MAX_CHANNEL
            else:
                self.channel -= 1 

    def volume_up(self) -> None:
        """
        Method to increase the tv volume
        """
        if self.status:
            self.muted = False
            if self.volume != Television.MAX_VOLUME:
                self.volume += 1
    
    def volume_down(self) -> None:
        """
        Method to decrease the tv volume
        """
        if self.status:
            self.muted = False
            if self.volume != Television.MIN_VOLUME:
                self.volume -= 1
    
    def __str__(self) -> str:
        """
        Method to show the tv status
        :return: tv status
        """
        if self.muted:
            return f"Power = {self.status}, Channel = {self.channel}, Volume = {Television.MIN_VOLUME}"
        else:
            return f"Power = {self.status}, Channel = {self.channel}, Volume = {self.volume}" 

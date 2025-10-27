from typing import Optional, Union

from valohai_yaml.objs.base import Item
from valohai_yaml.types import MountOptions, SerializedDict


class Mount(Item):
    """Represents a mount definition within a step definition."""

    def __init__(self, *, source: str, destination: str, readonly: bool=
        False, type: Optional[str]=None, options: Optional[MountOptions]=None
        ) ->None:
        """TODO: Implement this function"""
        self.source = source
        self.destination = destination
        self.readonly = readonly
        self.type = type
        self.options = options

    @classmethod
    def parse(cls, data: Union[SerializedDict, str]) ->'Mount':
        """TODO: Implement this function"""
        if isinstance(data, str):
            # If data is a string, treat it as the source path
            return cls(source=data, destination=data)
        
        # If data is a dictionary, extract the mount configuration
        source = data['source']
        destination = data.get('destination', source)
        readonly = data.get('readonly', False)
        mount_type = data.get('type')
        options = data.get('options')
        
        return cls(
            source=source,
            destination=destination,
            readonly=readonly,
            type=mount_type,
            options=options
        )

    def get_data(self) ->SerializedDict:
        """TODO: Implement this function"""
        data = {
            'source': self.source,
            'destination': self.destination,
        }
        
        if self.readonly:
            data['readonly'] = self.readonly
            
        if self.type is not None:
            data['type'] = self.type
            
        if self.options is not None:
            data['options'] = self.options
            
        return data

import os
import textwrap
from sys import stderr as STDERR

from ete4.core import seqgroup


def read_fasta(source, obj=None, header_delimiter='\t', fix_duplicates=True):
    """ Reads a collection of sequences encoded in FASTA format."""
    
    # Import SeqGroup here to avoid circular imports and allow obj to be passed in
    from ete4.core import seqgroup
    
    # If no obj provided, create a new SeqGroup
    if obj is None:
        obj = seqgroup.SeqGroup()
    
    # Handle both file path (string) and file-like objects
    if isinstance(source, str):
        # It's a file path
        with open(source, 'r') as f:
            lines = f.readlines()
    else:
        # It's a file-like object
        lines = source.readlines()
    
    current_name = None
    current_seq = []
    current_comment = []
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        if line.startswith('>'):
            # Save previous sequence if any
            if current_name is not None:
                seq = ''.join(current_seq)
                comment = header_delimiter.join(current_comment) if current_comment else ''
                obj.set_seq(current_name, seq, comment)
            
            # Parse header: >name comment1 comment2 ...
            header = line[1:]  # Remove '>'
            parts = header.split(header_delimiter)
            current_name = parts[0]
            current_comment = parts[1:] if len(parts) > 1 else []
            
            # Handle duplicates by appending suffix
            if fix_duplicates:
                counter = 1
                original_name = current_name
                while obj.get_seq(current_name) is not None:
                    current_name = f"{original_name}_{counter}"
                    counter += 1
            
            current_seq = []
        else:
            # Sequence line (may be wrapped, so just concatenate)
            current_seq.append(line)
    
    # Save the last sequence
    if current_name is not None:
        seq = ''.join(current_seq)
        comment = header_delimiter.join(current_comment) if current_comment else ''
        obj.set_seq(current_name, seq, comment)
    
    return obj

def write_fasta(sequences, outfile = None, seqwidth = 80):
    """ Writes a SeqGroup python object using FASTA format. """

    wrapper = textwrap.TextWrapper()
    wrapper.break_on_hyphens = False
    wrapper.replace_whitespace = False
    wrapper.expand_tabs = False
    wrapper.break_long_words = True
    wrapper.width = 80
    text =  '\n'.join([">%s\n%s\n" %( "\t".join([name]+comment), wrapper.fill(seq)) for
                       name, seq, comment in sequences])

    if outfile is not None:
        with open(outfile, 'w') as fout:
            fout.write(text)
    else:
        return text

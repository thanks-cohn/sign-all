// Adapted from PDFCraft form-filler.ts. Change only supported, edited fields.
import {PDFTextField,PDFCheckBox,PDFRadioGroup,PDFDropdown} from './writer.mjs'
import {writable} from './document.js'
export async function controls(session){
  const pdf=await writable(session.bytes)
  const form=pdf.getForm()
  const fields=form.getFields()
  if(!fields.length || fields.length>200)throw Error('Requires 1–200 ordinary form fields.')
  const updates=[],container=document.createDocumentFragment()
  for(const field of fields){
    const label=document.createElement('label')
    label.textContent=field.getName()
    const text=field instanceof PDFTextField,box=field instanceof PDFCheckBox
    const radio=field instanceof PDFRadioGroup,choice=field instanceof PDFDropdown
    if(!(box||radio||text||choice) || (text && (field.isPassword()||field.isRichFormatted()||field.isFileSelector())) ||
       (choice && (field.isMultiselect()||field.isEditable())))
      throw Error('Unsupported form field: '+field.getName()+'. Only ordinary text, checks, radio and dropdown fields are supported.')
    const input=document.createElement(text?(field.isMultiline()?'textarea':'input'):box?'input':'select')
    input.disabled=field.isReadOnly()
    if(box){
      input.type='checkbox'
      const initial=input.checked=field.isChecked()
      updates.push(()=>{if(input.checked!==initial)input.checked?field.check():field.uncheck()})
    }else if(text){
      if(field.getMaxLength())input.maxLength=field.getMaxLength()
      const initial=input.value=field.getText()||''
      updates.push(()=>{if(input.value!==initial)field.setText(input.value)})
    }else{
      const initial=radio?field.getSelected():field.getSelected()[0]
      for(const value of field.getOptions())input.add(new Option(value,value))
      input.value=initial??''
      updates.push(()=>{if(input.value && input.value!==initial)field.select(input.value)})
    }
    label.append(input)
    container.append(label)
  }
  return {container,apply:async()=>{
    for(const update of updates)update()
    form.updateFieldAppearances()
    return pdf.save({updateFieldAppearances:false})
  }}
}

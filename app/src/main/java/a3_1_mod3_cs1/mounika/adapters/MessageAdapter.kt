package a3_1_mod3_cs1.mounika.adapters

import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.TextView
import androidx.recyclerview.widget.RecyclerView
import a3_1_mod3_cs1.mounika.R

class MessageAdapter(
    private val messages: List<Pair<String, Boolean>>
) : RecyclerView.Adapter<MessageAdapter.MessageViewHolder>() {

    class MessageViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
        val tvMessage: TextView = itemView.findViewById(R.id.tvMessage)
    }

    override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): MessageViewHolder {
        val view = LayoutInflater.from(parent.context)
            .inflate(R.layout.item_message, parent, false)
        return MessageViewHolder(view)
    }

    override fun onBindViewHolder(holder: MessageViewHolder, position: Int) {
        val (text, isUser) = messages[position]
        holder.tvMessage.text = text

        if (isUser) {
            holder.tvMessage.setBackgroundResource(R.drawable.bg_user_message)
            holder.tvMessage.setTextColor(holder.itemView.context.getColor(android.R.color.white))
        } else {
            holder.tvMessage.setBackgroundResource(R.drawable.bg_assistant_message)
            holder.tvMessage.setTextColor(holder.itemView.context.getColor(android.R.color.black))
        }
    }

    override fun getItemCount(): Int = messages.size
}
const { Client, GatewayIntentBits } = require("discord.js");
const axios = require("axios");
require("dotenv").config();

// Create client
const client = new Client({
  intents: [
    GatewayIntentBits.Guilds,
    GatewayIntentBits.GuildMessages,
    GatewayIntentBits.MessageContent,
    GatewayIntentBits.GuildMessageReactions, // Needed to capture reactions
  ],
});

// ✅ Confirm bot login
client.once("ready", () => {
  console.log(`✅ Logged in as ${client.user.tag}`);
});

// Handle messages
client.on("messageCreate", async (msg) => {
  if (msg.author.bot) return;
  if (!msg.content.startsWith("!ask")) return;

  const question = msg.content.replace("!ask", "").trim();

  if (!question) {
    return msg.reply("Please include a question after `!ask`.");
  }

  await msg.channel.sendTyping();

  try {
    if (!process.env.API_URL) {
      throw new Error("API_URL missing in .env");
    }

    const res = await axios.post(process.env.API_URL, { question });

    const answer = res.data.answer || "No answer returned.";

    const reply = await msg.reply(answer);

    // Add reactions for feedback
    await reply.react("👍");
    await reply.react("👎");

  } catch (error) {
    console.error("❌ API Error:", error.message);
    await msg.reply("Sorry, I could not fetch an answer.");
  }
});

// ✅ Handle reactions for feedback
client.on("messageReactionAdd", async (reaction, user) => {
  if (user.bot) return; // Ignore bot reactions

  const { message, emoji } = reaction;

  // Only handle 👍 and 👎
  if (emoji.name !== "👍" && emoji.name !== "👎") return;

  try {
    const feedbackUrl = process.env.API_URL.replace("/rag-query", "/feedback");

    await axios.post(feedbackUrl, {
      question: message.content.replace("!ask", "").trim(), // original question
      answer: message.content, // bot reply (or store actual answer text)
      rating: emoji.name,
    });

    console.log(`📝 Feedback sent: ${emoji.name}`);
  } catch (error) {
    console.error("❌ Failed to send feedback:", error.message);
  }
});

// Login
client.login(process.env.DISCORD_TOKEN);